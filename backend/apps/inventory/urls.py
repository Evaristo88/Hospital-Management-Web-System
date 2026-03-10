from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MedicationStockViewSet

router = DefaultRouter()
router.register("medications", MedicationStockViewSet, basename="medication-stock")

urlpatterns = [path("", include(router.urls))]
