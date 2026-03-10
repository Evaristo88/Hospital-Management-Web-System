from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
import pyotp

from .models import User, UserMFASecret
from .serializers import (
    HMSJWTSerializer,
    TOTPSetupResponseSerializer,
    TOTPVerifySerializer,
    UserSerializer,
)


class SecureTokenObtainView(TokenObtainPairView):
    serializer_class = HMSJWTSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("username")
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]

    @action(detail=False, methods=["get"], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)

    @action(detail=False, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def setup_totp(self, request):
        """
        Creates or rotates a TOTP shared secret for the authenticated user.
        Returns provisioning URI and QR URI payload for authenticator apps.
        """

        secret = pyotp.random_base32()
        mfa_secret, _ = UserMFASecret.objects.get_or_create(user=request.user)
        mfa_secret.totp_secret = secret
        mfa_secret.is_verified = False
        mfa_secret.save(update_fields=["totp_secret", "is_verified", "updated_at"])

        issuer_name = "Secure HMS"
        totp = pyotp.TOTP(secret)
        provisioning_uri = totp.provisioning_uri(name=request.user.username, issuer_name=issuer_name)

        serializer = TOTPSetupResponseSerializer(
            data={
                "provisioning_uri": provisioning_uri,
                "qr_uri": provisioning_uri,
            }
        )
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data)

    @action(detail=False, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def verify_totp(self, request):
        """
        Verifies a one-time code from authenticator app and activates MFA.
        """

        serializer = TOTPVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        mfa_secret = getattr(request.user, "mfa_secret", None)
        if not mfa_secret:
            return Response({"detail": "TOTP setup is required before verification."}, status=400)

        totp = pyotp.TOTP(mfa_secret.totp_secret)
        if not totp.verify(serializer.validated_data["code"], valid_window=1):
            return Response({"detail": "Invalid TOTP code."}, status=400)

        mfa_secret.is_verified = True
        mfa_secret.save(update_fields=["is_verified", "updated_at"])
        request.user.mfa_enabled = True
        request.user.save(update_fields=["mfa_enabled"])
        return Response({"detail": "TOTP verified and MFA activated."})
