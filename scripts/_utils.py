#!/usr/bin/env python3
"""
TidyFactor Brain — Core Utility Helpers
"""
import os
import sys
import json
from pathlib import Path
from typing import Dict, List, Any, Optional

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

def get_home_dir() -> Path:
    return Path.home()

def get_antigravity_root() -> Path:
    return get_home_dir() / ".gemini" / "antigravity-ide"

def get_knowledge_root() -> Path:
    return get_home_dir() / ".gemini" / "knowledge"

def get_config_root() -> Path:
    return get_home_dir() / ".gemini" / "config"

def format_bytes(size_bytes: int) -> str:
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

def log_info(msg: str) -> None:
    print(f"[INFO] {msg}")

def log_success(msg: str) -> None:
    print(f"[SUCCESS] {msg}")

def log_warning(msg: str) -> None:
    print(f"[WARNING] {msg}")

def log_error(msg: str) -> None:
    print(f"[ERROR] {msg}")
