#!/usr/bin/env python3
"""Normalize Sentinel scene metadata into acquisition and cloud-cover fields.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"title":"S2A_MSIL1C_20260506T070809","date":"2026-05-06T07:08:09Z","platform":"sentinel-2a","cloud":12.5}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"title": data.get("title", ""), "acquired": data.get("date", ""), "platform": data.get("platform", ""), "cloud_pct": float(data.get("cloud", 0))}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
