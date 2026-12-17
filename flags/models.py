from django.db import models

class Environment(models.Model):
    name = models.SlugField(max_length=80, unique=True)
    description = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class FeatureFlag(models.Model):
    key = models.SlugField(max_length=120, unique=True)
    name = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    enabled = models.BooleanField(default=False)
    rollout_percentage = models.PositiveSmallIntegerField(default=100)
    environments = models.ManyToManyField(Environment, related_name="flags", blank=True)
    allowed_subjects = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.key

class EvaluationEvent(models.Model):
    flag_key = models.CharField(max_length=120, db_index=True)
    environment = models.CharField(max_length=80)
    subject = models.CharField(max_length=255)
    enabled = models.BooleanField()
    reason = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    def __str__(self):
        return f"{self.flag_key}:{self.subject}:{self.enabled}"
