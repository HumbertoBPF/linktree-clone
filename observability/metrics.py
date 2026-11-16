from config import OLTP_METRIC_ENDPOINT, METRIC_EXPORT_INTERVAL

from opentelemetry import metrics
from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader

# Point at the local CloudWatch agent, which forwards to CloudWatch
exporter = OTLPMetricExporter(endpoint=OLTP_METRIC_ENDPOINT)
reader = PeriodicExportingMetricReader(exporter, export_interval_millis=METRIC_EXPORT_INTERVAL
                                       )
metric_provider = MeterProvider(metric_readers=[reader])
metrics.set_meter_provider(metric_provider)

# Create and record a metric
meter = metrics.get_meter("linktree-application")