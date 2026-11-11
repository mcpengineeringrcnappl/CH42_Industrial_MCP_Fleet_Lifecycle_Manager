"""Chapter 42 domain computation; owned by this backend."""
import hashlib
import ipaddress
import json
import re
import statistics
import time
from collections import deque
from datetime import datetime, timezone
from urllib.parse import urlsplit
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from jsonschema import Draft202012Validator

def result(summary, facts, allowed=True, patch=None):
    return {'allowed': bool(allowed), 'summary': summary, 'facts': facts, 'proposed_patch': patch or {}}

def evaluate(record, parameters):
    data = record['data']
    action = parameters.get('action', 'upgrade')
    permitted = data['compatible'] and parameters.get('wave_percent', 10) <= 25
    if action == 'retire':
        permitted = data['dependents'] == 0 and parameters.get('credentials_revoked', False)
    return result('Fleet upgrade/retirement policy checked against ownership, compatibility and credential revocation.', {'instance': data['instance'], 'version': data['version'], 'compatible': data['compatible'], 'dependents': data['dependents'], 'requested_action': action, 'wave_percent': parameters.get('wave_percent', 10), 'actual_runtime_change': False}, permitted, {'lifecycle_review': action})
