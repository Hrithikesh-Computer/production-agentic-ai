# Repository Reading Guide

This repository is a documentation-led engineering knowledge base with a few
bounded local reference implementations. Read the articles as engineering
arguments and research records, not as API documentation for a complete
product. They describe production problems, compare approaches, and record
trade-offs and evidence.

Diagrams may describe a proposed design or a system not present in the code.
The reference implementations are isolated educational slices; they do not
form an operational Agentic AI service or an end-to-end CRM product.

## Packaging and Dependency Reality

This repository is not presented as a reusable installed Python package API.
The editable-install metadata in [`pyproject.toml`](../pyproject.toml) is a
lightweight project configuration, not a claim of a production runtime surface.

- Executed code is in the local source tree, especially
  [`04-reference-implementation/adaptive-response-filter`](../04-reference-implementation/adaptive-response-filter/).
- The repository does not claim to ship a production Python package, web
  framework, or runtime service.
- It is a documentation and reference workspace first, with small local
  implementation slices.

## Evidence-First Evaluation

Any technical or customer-facing evaluation should follow the
[evidence-first methodology](../prompts/architecture-presales-evaluation.md).
Separate:

- what is present and executable;
- what is documented only;
- what is design intent or hypothesis; and
- what cannot be verified from the repository.

Research articles and architecture sketches are records and proposals; they
are not automatically production capabilities.

## Suggested Reading Sequence

1. Start with an article's problem, hypothesis, evidence, and decision.
2. Read its diagrams as conceptual architecture; check what is measured,
   illustrative, or proposed but not implemented.
3. Inspect linked reference modules to see only the executable subset.
4. Run the local tests and demo. They verify that subset, not production
   benchmarks unless an article explicitly says otherwise.
5. Consult [`ROADMAP.md`](../ROADMAP.md) for scope and the distinction between
   current dependencies, implemented code, and future research context.

The repository is best read in three complementary layers:

1. Articles and engineering analysis.
2. Diagrams and architecture narratives.
3. Local Python reference implementations and their tests.

These layers are not interchangeable. An article may discuss a gateway,
streaming UI, or data plane that is absent from the local code.

## Active Dependencies vs. Systemic Context

The local execution boundary consists of the Python standard library, the
checked-in development tools (pytest, Ruff, and mypy), and the local source
tree. Broader possibilities in the narrative—such as FastAPI, Pydantic,
Redis/Postgres, browser adapters, managed LLM or observability SDKs, and
deployment infrastructure—are not required to run the local tests, demo, or
lint checks.

The current reference slices can be exercised without external services.
Retry and fallback callbacks model local session behavior; they are not
connected to a real transport.

## Article-to-Code Alignment Rule

Every article, architecture note, and claim should be one of:

- implemented locally in Python or a checked-in prototype;
- explicitly described as conceptual design or future-state hypothesis; or
- archived as historical material and not current guidance.

For implemented claims, link the exact code or test. For conceptual claims,
label them as design intent or future work. Do not describe unsupported claims
as active runtime or production features.

Examples:

- [Adaptive response delivery](../03-production-lessons/01-adaptive-response-delivery.md)
  maps to the local filter implementation and its tests.
- [Authority and intent](../01-agent-architecture/01-agent-authority-and-intent.md)
  maps to a bounded evaluator, not a production identity or authority service.
- The [CRM prototype](../prototypes/crm_operational_copilot/) is a local mock,
  not a live CRM or deployment path.

This rule keeps the narrative and checked-in evidence within the same scope.
