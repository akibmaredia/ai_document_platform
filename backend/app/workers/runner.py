from __future__ import annotations

import logging

from rq import Connection, Worker

from app.core.config import get_settings
from app.core.constants import DEFAULT_QUEUE_NAME
from app.core.logging import configure_logging
from app.workers.queue import get_redis_connection


def main() -> None:
  settings = get_settings()
  configure_logging(settings.log_level)

  logging.getLogger(__name__).info("Starting worker for queue %s", DEFAULT_QUEUE_NAME)

  connection = get_redis_connection()
  with Connection(connection):
    worker = Worker([DEFAULT_QUEUE_NAME])
    worker.work()


if __name__ == "__main__":
  main()
