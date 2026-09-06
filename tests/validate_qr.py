#!/usr/bin/env python3
"""Compatibility entry point for the native MoneyMoney QR contract check."""

import runpy
from pathlib import Path


runpy.run_path(Path(__file__).with_name("test_qr.py"), run_name="__main__")
