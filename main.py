import logging
from fastapi import FastAPI
from opentelemetry.logs import set_logger_provider
from opentelemetry.exporter.otlp.proto.http._log_exporter import OTLPLogExporter
from opentelemetry.instrumentation.logging import LoggingInstrumentor
from opentelemetry.sdk.logs import LoggerProvider
from opentelemetry.sdk.logs.export import (
    BatchLogRecordProcessor,
    ConsoleLogRecordExporter,
    SimpleLogRecordProcessor,
)
from opentelemetry.sdk.resources import Resource

# 1 Define service metadata (Dynatrace maps service.name automatically)
resource = Resource.create({"service.name": "basic-fastapi-otel"})

# 2 Set up the OTLP HTTP Exporter (reads OTEL_EXPORTER_OTLP_LOGS_ENDPOINT automatically)
logger_provider = LoggerProvider(resource=resource)
set_logger_provider(logger_provider)
#logger_provider.add_log_record_processor(BatchLogRecordProcessor(OTLPLogExporter()))
logger_provider.add_log_record_processor(SimpleLogRecordProcessor(ConsoleLogRecordExporter()))

# 3 Bridge Python's standard logging to OpenTelemetry
LoggingInstrumentor().instrument(log_handler_level=logging.INFO)
logging.getLogger().setLevel(logging.INFO)



app = FastAPI()


@app.get("/")
async def root():
    logging.info("Handling root request", extra={"custom.attribute": "test-value"})
    return {"message": "Hello World"}

