from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AiPromptViewSet


router = DefaultRouter()
router.register("prompts", AiPromptViewSet, basename="ai-prompts")

urlpatterns = [
    path("", include(router.urls)),
]
