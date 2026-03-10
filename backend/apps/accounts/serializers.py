from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "role",
            "mfa_enabled",
            "must_rotate_password",
            "is_active",
        )
        read_only_fields = ("id", "mfa_enabled", "must_rotate_password")


class HMSJWTSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user.role
        token["mfa_enabled"] = user.mfa_enabled
        return token

    def create(self, validated_data):
        return HMSJWTSerializer(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        return instance


class TOTPSetupResponseSerializer(serializers.Serializer):
    provisioning_uri = serializers.CharField()
    qr_uri = serializers.CharField()

    def create(self, validated_data):
        return TOTPSetupResponseSerializer(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        return instance


class TOTPVerifySerializer(serializers.Serializer):
    code = serializers.CharField(min_length=6, max_length=8)

    def create(self, validated_data):
        return TOTPVerifySerializer(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        return instance
