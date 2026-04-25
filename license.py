"""License gate — time-bound demo enforcement for Vera-deployed apps."""
from __future__ import annotations

import json
import time
from pathlib import Path

_LICENSE_FILE = Path(__file__).parent / "license.json"
_WARN_DAYS = 5  # show banner within this many days of expiry


def _load() -> dict | None:
    if not _LICENSE_FILE.exists():
        return None
    try:
        return json.loads(_LICENSE_FILE.read_text())
    except Exception:
        return None


def status() -> dict:
    """Return license status dict used by the app and middleware."""
    lic = _load()
    now = time.time()

    if lic is None:
        return {"ok": True, "demo": False, "expired": False, "banner": None}

    expires_ts = lic.get("expires_ts", 0)
    label = lic.get("label", "Demo")
    days_left = max(0, int((expires_ts - now) / 86400))
    expired = now > expires_ts

    banner = None
    if expired:
        banner = f"⚠ This {label} license has expired. Contact your administrator to renew."
    elif days_left <= _WARN_DAYS:
        banner = f"This {label} license expires in {days_left} day{'s' if days_left != 1 else ''}."

    return {
        "ok": not expired,
        "demo": True,
        "expired": expired,
        "days_left": days_left,
        "label": label,
        "banner": banner,
    }
