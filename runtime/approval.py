"""Offline reference. No network, model or transport integration."""
import hashlib
import json
from dataclasses import dataclass

def digest(payload):
    return hashlib.sha256(json.dumps(payload, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()

@dataclass(frozen=True)
class Approval:
    revision: str
    action: str
    target: str
    payload_hash: str
    verified_admin: bool
    revoked: bool = False

def authorized(approval, *, revision, action, target, payload, production=False):
    return bool(production and approval and approval.verified_admin
                and not approval.revoked and approval.revision == revision
                and approval.action == action and approval.target == target
                and approval.payload_hash == digest(payload))
