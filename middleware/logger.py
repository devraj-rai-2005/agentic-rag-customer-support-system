import time

from config.logger import (
    logger
)


def log_request(
    session,
    query
):

    logger.info(
        f"{session} : {query}"
    )


def log_latency(
    start
):

    logger.info(
        time.time() - start
    )