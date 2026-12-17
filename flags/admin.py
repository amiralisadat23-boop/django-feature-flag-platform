from django.contrib import admin
from .models import Environment, FeatureFlag, EvaluationEvent

@admin.register(Environment)
class EnvironmentAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)

@admin.register(FeatureFlag)
class FeatureFlagAdmin(admin.ModelAdmin):
    list_display = ("key", "name", "enabled", "rollout_percentage", "updated_at")
    list_filter = ("enabled", "environments")
    search_fields = ("key", "name")

@admin.register(EvaluationEvent)
class EvaluationEventAdmin(admin.ModelAdmin):
    list_display = ("flag_key", "environment", "subject", "enabled", "reason", "created_at")
    list_filter = ("enabled", "reason", "environment")
    search_fields = ("flag_key", "subject")
    readonly_fields = [field.name for field in EvaluationEvent._meta.fields]
