"""Turns on OpenTelemetry tracing for the assistant. With no settings, spans go to a local file
(traces.jsonl). Set the standard OTEL_EXPORTER_OTLP_* variables to send them to a tracing backend
instead (Langfuse, LangSmith, or any OpenTelemetry collector). See otlp.env.example."""
import os
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter, SimpleSpanProcessor

def setup(path="traces.jsonl"):
    provider = TracerProvider(resource=Resource.create({"service.name": "northwind-assistant"}))
    if os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT"):          # real backend: OTLP over HTTP
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))   # reads endpoint + headers from env
    else:                                                       # course recording: one JSON line per span
        f = open(path, "a")
        provider.add_span_processor(SimpleSpanProcessor(
            ConsoleSpanExporter(out=f, formatter=lambda s: s.to_json(indent=None) + "\n")))
    trace.set_tracer_provider(provider)
    return provider
