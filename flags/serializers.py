from rest_framework import serializers
from .models import Environment, FeatureFlag, EvaluationEvent

class EnvironmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Environment
        fields = ["id", "name", "description", "created_at"]
        read_only_fields = ["id", "created_at"]

class FeatureFlagSerializer(serializers.ModelSerializer):
    environments = serializers.SlugRelatedField(
        many=True, slug_field="name", queryset=Environment.objects.all(), required=False
    )
    class Meta:
        model = FeatureFlag
        fields = [
            "id", "key", "name", "description", "enabled", "rollout_percentage",
            "environments", "allowed_subjects", "created_at", "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_rollout_percentage(self, value):
        if not 0 <= value <= 100:
            raise serializers.ValidationError("Must be between 0 and 100.")
        return value

    def validate_allowed_subjects(self, value):
        if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
            raise serializers.ValidationError("Expected a list of subject identifiers.")
        return value

class EvaluationRequestSerializer(serializers.Serializer):
    flag_key = serializers.SlugField()
    environment = serializers.SlugField()
    subject = serializers.CharField(max_length=255)

class EvaluationEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = EvaluationEvent
        fields = "__all__"
