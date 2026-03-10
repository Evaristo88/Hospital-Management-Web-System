from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ClinicalNoteViewSet

router = DefaultRouter()
router.register("notes", ClinicalNoteViewSet, basename="ehr-notes")

urlpatterns = [path("", include(router.urls))]
