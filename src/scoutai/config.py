"""
ScoutAI Configuration

This module loads settings from environment variables.
Why a dedicated config file? Because you NEVER want API keys or file paths
hardcoded across your actual logic. Centralize it here, import it everywhere.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Path(__file__) = this file's location on disk
# .resolve() = absolute path
# .parent.parent.parent = climb up: config.py -> scoutai/ -> src/ -> project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")

DATABASE_PATH = PROJECT_ROOT / os.getenv("DATABASE_PATH", "data/scoutai.db")
OUTPUT_DIR = PROJECT_ROOT / os.getenv("OUTPUT_DIR", "outputs")


def validate_config():
    """
    Check that required settings exist before the app tries to use them.

    A missing API key deep in an agent loop gives you a cryptic
    AuthenticationError. This gives you a clear message at startup.
    """
    errors = []

    if not ANTHROPIC_API_KEY:
        errors.append(
            "ANTHROPIC_API_KEY is not set. "
            "Copy .env.example to .env and add your key."
        )

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if errors:
        raise EnvironmentError(
            "Configuration errors:\n" + "\n".join(f"  - {e}" for e in errors)
        )

    return True