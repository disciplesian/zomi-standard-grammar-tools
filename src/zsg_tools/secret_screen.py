"""Conservative release credential screen. Emits booleans only, never matches or values."""
import base64
import json
import re
from pathlib import Path

PATTERNS = (
    re.compile(rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"),
    re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|hf_[A-Za-z0-9]{30,}|sb_secret_[A-Za-z0-9_-]{15,}|sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{24,}|AIza[A-Za-z0-9_-]{35}|(?:AKIA|ASIA)[A-Z0-9]{16})\b"),
)
JWT = re.compile(rb"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b")
def sensitive_name(path):
    name=Path(path).name.casefold()
    return (name==".env" or (name.startswith(".env.") and name not in {".env.example",".env.sample",".env.template"})
            or name in {"credentials.json","service-account.json","service_account.json","id_rsa","id_ed25519",".npmrc"}
            or name.endswith((".pem",".key",".p12",".pfx",".keystore",".jks")))
def sensitive_bytes(data):
    if any(pattern.search(data) for pattern in PATTERNS): return True
    for token in JWT.finditer(data):
        try:
            body=token.group().split(b".")[1]
            claims=json.loads(base64.urlsafe_b64decode(body+b"="*((-len(body))%4)))
            if isinstance(claims,dict) and claims.get("role") in {"service_role","supabase_admin","postgres","authenticated","anon"}: return True
        except (ValueError,TypeError,UnicodeError): continue
    return False
def contains_sensitive_material(path):
    if sensitive_name(path): return True
    tail=b""
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            data=tail+chunk
            if sensitive_bytes(data): return True
            tail=data[-32768:]
    return False

