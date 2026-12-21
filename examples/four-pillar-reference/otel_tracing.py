# mypy: disable-error-code=import-not-found
"""Optional OpenTelemetry SDK setup; the base demo remains dependency-free."""
from __future__ import annotations

import os
from typing import Any


def create_tracer(service_name: str = "four-pillar-reference") -> tuple[Any, Any]:
    """Return (tracer, provider); caller must shut down the provider."""
    try:
        from opentelemetry import trace  # type: ignore[import-not-found]
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import (
            OTLPSpanExporter,  # type: ignore[import-not-found]
        )
        from opentelemetry.sdk.resources import (
            Resource,  # type: ignore[import-not-found]
        )
        from opentelemetry.sdk.trace import (
            TracerProvider,  # type: ignore[import-not-found]
        )
        from opentelemetry.sdk.trace.export import (
            BatchSpanProcessor,  # type: ignore[import-not-found]
        )
    except ImportError as exc:
        raise RuntimeError(
            "Install requirements-otel.txt to enable the OpenTelemetry SDK"
        ) from exc

    endpoint = os.getenv(
        "OTEL_EXPORTER_OTLP_TRACES_ENDPOINT",
        "http://127.0.0.1:4318/v1/traces",
    )
    provider = TracerProvider(resource=Resource.create({"service.name": service_name}))
    provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint)))
    trace.set_tracer_provider(provider)
    return trace.get_tracer(service_name), provider
