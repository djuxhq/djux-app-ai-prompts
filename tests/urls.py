from django.urls import include, path


urlpatterns = [
    path("api/ai-prompts/", include("ai_prompts.urls")),
]
