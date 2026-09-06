#!/usr/bin/env python3
"""Validate the native MoneyMoney QR challenge contract."""

import re
from pathlib import Path


LUA_SOURCE = (Path(__file__).parent.parent / "EquatePlus.lua").read_text()


def require(pattern: str, description: str) -> None:
    if re.search(pattern, LUA_SOURCE, flags=re.DOTALL) is None:
        raise AssertionError(f"Missing {description}")


# MoneyMoney 2.4.72+ renders the dispatcher response as a native QR challenge.
# The extension must pass that response through instead of embedding a QR encoder.
require(
    r'local\s+challenge\s*=\s*json\["dispatcherInformation"\]\["response"\]',
    "dispatcher response extraction",
)
require(
    r"return\s*\{[^}]*challenge\s*=\s*challenge\s*,"
    r"[^}]*poll\s*=\s*true\s*,"
    r'[^}]*tanMethod\s*=\s*\{\s*name\s*=\s*"QR-Code"\s*\}',
    "native QR challenge response",
)
require(
    r'o\.fidoUafSessionId\.v="\.\.session_id.*?json\["status"\]\s*==\s*"succeeded"',
    "FIDO polling completion check",
)

if "QR = (function()" in LUA_SOURCE:
    raise AssertionError("Legacy embedded QR generator must not be restored")

print("PASS: native MoneyMoney QR challenge and polling contract")
