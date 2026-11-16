import logging
from logging.handlers import RotatingFileHandler, SysLogHandler

from config import APP_NAME, ENVIRONMENT

# Set up the logger
logger = logging.getLogger(APP_NAME)
logger.setLevel(logging.INFO)

if ENVIRONMENT == "dev":
    # Create a rotating file handler (10 MB per file, keep 3 backups)
    handler = RotatingFileHandler("log/messages/app.log", maxBytes=10_000_000, backupCount=3)
else:
    # Send logs to the local syslog socket (/dev/log), which accepts messages
    # from non-root users and writes them to /var/log/messages on your behalf
    handler = SysLogHandler(address='/dev/log')

# Format logs with a clear timestamp for CloudWatch to parse
formatter = logging.Formatter(
    fmt="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
handler.setFormatter(formatter)
logger.addHandler(handler)