#!/usr/bin/env python3
"""Fill wrangler-action.toml placeholders without sed (safe for | in secrets)."""
from __future__ import annotations

import os
import sys
from pathlib import Path


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "wrangler-action.toml")
    text = path.read_text()
    # domain = "${DOMAIN}" -> domain = ["example.com"]
    domain = os.environ.get("DOMAIN", "")
    text = text.replace('"${DOMAIN}"', domain)
    for key in (
        "NAME",
        "CUSTOM_DOMAIN",
        "ADMIN",
        "PASSWORD",
        "JWT_SECRET",
        "R2_BUCKET_NAME",
        "PROJECT_LINK",
        "ANALYSIS_CACHE",
        "AI_MODEL",
        "LINUXDO_CLIENT_ID",
        "LINUXDO_CLIENT_SECRET",
        "LINUXDO_CALLBACK_URL",
        "KV_NAMESPACE_ID",
        "D1_DATABASE_ID",
    ):
        text = text.replace("${" + key + "}", os.environ.get(key, ""))
    path.write_text(text)
    print(f"templated {path} without sed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
