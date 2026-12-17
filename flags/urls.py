from django.urls import path
from .views import (
    EnvironmentListCreateView, FeatureFlagListCreateView,
    FeatureFlagDetailView, EvaluateFlagView,
)

urlpatterns = [
    path("environments/", EnvironmentListCreateView.as_view(), name="environment-list"),
    path("flags/", FeatureFlagListCreateView.as_view(), name="flag-list"),
    path("flags/<int:pk>/", FeatureFlagDetailView.as_view(), name="flag-detail"),
    path("evaluate/", EvaluateFlagView.as_view(), name="flag-evaluate"),
]
