"""
Retry Logic with Exponential Backoff
  - 1st retry: wait 1 second
  - 2nd retry: wait 2 seconds
  - 3rd retry: wait 4 seconds
"""

import asyncio
import logging
from anthropic import (
    APITimeoutError,
    RateLimitError,
    InternalServerError,
    APIConnectionError,
)
from scoutai.utils.errors import APIError

logger = logging.getLogger("scoutai")

RETRYABLE_EXCEPTIONS = (
    APITimeoutError,
    RateLimitError,
    InternalServerError,
    APIConnectionError,
)


async def retry_async(func, max_retries: int = 3, base_delay: float = 1.0,
                       description: str = "API call"):
    """
    Run an async function with retries on transient failures.

    Args:
        func: The function to call (use a lambda to wrap calls with arguments)
        max_retries: How many times to retry before giving up
        base_delay: Starting wait time in seconds (doubles each retry)
        description: What this call is for (used in log messages)

    Returns:
        Whatever the function returns on success

    Raises:
        APIError: If all retries are exhausted or error isn't retryable
    """
    last_exception = None

    for attempt in range(max_retries + 1):
        try:
            result = func()
            if asyncio.iscoroutine(result):
                result = await result
            return result

        except RETRYABLE_EXCEPTIONS as e:
            last_exception = e
            if attempt < max_retries:
                delay = base_delay * (2 ** attempt)
                logger.warning(
                    f"{description} failed (attempt {attempt + 1}/{max_retries + 1}): "
                    f"{type(e).__name__}: {e}. Retrying in {delay}s..."
                )
                await asyncio.sleep(delay)
            else:
                logger.error(
                    f"{description} failed after {max_retries + 1} attempts. "
                    f"Last error: {type(e).__name__}: {e}"
                )

        except Exception as e:
            logger.error(f"{description} failed with non-retryable error: {e}")
            raise APIError(
                message=f"{description} failed: {e}",
                details={"original_error": str(e), "error_type": type(e).__name__}
            ) from e

    raise APIError(
        message=f"{description} failed after {max_retries + 1} attempts",
        details={"last_error": str(last_exception)}
    ) from last_exception