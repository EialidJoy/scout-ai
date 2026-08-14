import sys
import logging

sys.path.insert(0, "src")

from scoutai import validate_config, __version__
from scoutai.config import CLAUDE_MODEL, DATABASE_PATH, OUTPUT_DIR

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("scoutai")


def main():
    print(f"\n{'='*50}")
    print(f"  ScoutAI v{__version__}")
    print(f"  Multi-Agent Meeting Intelligence System")
    print(f"{'='*50}\n")

    # Step 1: Validate config
    try:
        validate_config()
        logger.info("Configuration validated successfully")
        logger.info(f"  Model: {CLAUDE_MODEL}")
        logger.info(f"  Database: {DATABASE_PATH}")
        logger.info(f"  Outputs: {OUTPUT_DIR}")
    except EnvironmentError as e:
        logger.error(f"Configuration error:\n{e}")
        sys.exit(1)

    try:
        from anthropic import Anthropic
        from scoutai.config import ANTHROPIC_API_KEY

        client = Anthropic(api_key=ANTHROPIC_API_KEY)
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=50,
            messages=[{"role": "user", "content": "Reply with only: ScoutAI ready"}],
        )
        reply = response.content[0].text
        logger.info(f"  API test: {reply}")
    except Exception as e:
        logger.error(f"API connection test failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()