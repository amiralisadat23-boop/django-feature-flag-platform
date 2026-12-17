import hashlib
from .models import Environment, FeatureFlag, EvaluationEvent

def evaluate_flag(flag_key: str, environment_name: str, subject: str) -> dict:
    try:
        flag = FeatureFlag.objects.get(key=flag_key)
    except FeatureFlag.DoesNotExist:
        return {"enabled": False, "reason": "flag_not_found"}

    try:
        environment = Environment.objects.get(name=environment_name)
    except Environment.DoesNotExist:
        return {"enabled": False, "reason": "environment_not_found"}

    if not flag.enabled:
        enabled, reason = False, "globally_disabled"
    elif not flag.environments.filter(pk=environment.pk).exists():
        enabled, reason = False, "environment_not_enabled"
    elif flag.allowed_subjects and subject in flag.allowed_subjects:
        enabled, reason = True, "allowlisted"
    elif flag.allowed_subjects:
        enabled, reason = False, "not_allowlisted"
    else:
        bucket_input = f"{flag.key}:{subject}".encode("utf-8")
        bucket = int(hashlib.sha256(bucket_input).hexdigest()[:8], 16) % 100
        enabled = bucket < flag.rollout_percentage
        reason = "rollout_enabled" if enabled else "outside_rollout"

    EvaluationEvent.objects.create(
        flag_key=flag.key, environment=environment.name, subject=subject,
        enabled=enabled, reason=reason,
    )
    return {"enabled": enabled, "reason": reason, "flag": flag.key, "environment": environment.name}
