import os

from dotenv import load_dotenv

# Injects the .env file values into os.environ
load_dotenv()

APP_NAME = "linktree-clone"

SESSION_EXPIRATION_MINUTES = 60

# RDS database connection credentials
RDS_USERNAME = os.getenv("RDS_USERNAME")
RDS_PASSWORD = os.getenv("RDS_PASSWORD")
RDS_HOSTNAME = os.getenv("RDS_HOSTNAME")
RDS_PORT = os.getenv("RDS_PORT")
RDS_DB_NAME = os.getenv("RDS_DB_NAME")

# Front-end origin for CORS set up
FRONT_END_ORIGIN = os.getenv("FRONT_END_ORIGIN")

# OLTP Metric Endpoint to send metrics to (CloudWatch Agent endpoint)
OLTP_METRIC_ENDPOINT = "http://localhost:4318/v1/metrics"

# Metric export interval in milliseconds
METRIC_EXPORT_INTERVAL = 60000

# Path the CloudWatch Agent watches
ENVIRONMENT = os.getenv("ENVIRONMENT")