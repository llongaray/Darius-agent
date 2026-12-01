"""Offline reference: editorial schedule and asset fingerprint. No Meta calls."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

def asset_hash(path):
    with Path(path).open("rb") as f:
        return sha256(f.read()).hexdigest()

def schedule_state(when, now, approved, grace_seconds=0):
    if when.tzinfo is None or now.tzinfo is None:
        raise ValueError("timezone required")
    if not approved:
        return "blocked"
    delta=(now.astimezone(timezone.utc)-when.astimezone(timezone.utc)).total_seconds()
    if delta < 0:
        return "waiting"
    if delta > grace_seconds:
        return "reschedule_required"
    return "due"
