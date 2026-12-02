# Changelog

All notable changes to the Reasoning Taxonomy Protocol
(RTP) will be documented in this file.

This project follows Semantic Versioning.

---

## [0.1.0] - 2026-12-02

### Initial Experimental Release

The first experimental release of the Reasoning
Taxonomy Protocol (RTP).

This release establishes a functional classification
foundation for observable reasoning activities.

### Added

#### Core Specification

- Reasoning Taxonomy Protocol specification v0.1.0.
- Five functional reasoning kingdoms.
- Fifteen initial reasoning taxa.
- Stable kingdom and taxon identifiers.
- Functional definitions and classification boundaries.
- Observable classification indicators.
- Behavior-first classification principles.

#### Five Kingdom Model

- Exploria: discovery and exploration.
- Constructia: structure formation.
- Evaluata: evaluation and assessment.
- Regulata: reasoning regulation.
- Evolutia: structural evolution.

#### Multi-Axis Classification

Introduced seven descriptive classification axes:

- Functional classification.
- Logical methods.
- Reasoning strategies.
- Reasoning life forms.
- Environmental conditions.
- Reasoning lineage.
- Operational states.

#### Classification Membership

- Primary taxon assignment.
- Secondary taxon assignment.
- Multiple kingdom membership.
- Provisional candidate taxa.
- Explicit preservation of classification uncertainty.

#### Classification States

Introduced three supported classification states:

- `classified`
- `ambiguous`
- `unclassified`

Unclassified reasoning records are treated as
valid records rather than validation failures.

#### Machine-Readable Taxon Registry

Added:

```text
registry/taxa.json
```

The registry contains:

- Five canonical reasoning kingdoms.
- Fifteen canonical reasoning taxa.
- Stable classification identifiers.
- Functional definitions.
- Observable indicators.
- Classification boundaries.

#### JSON Schema

Added:

```text
schemas/reasoning-taxon.schema.json
```

The schema defines:

- Required record fields.
- Supported data types.
- Taxon identifier format.
- Classification state conditions.
- Multi-axis classification fields.
- Observable evidence requirements.
- Environmental conditions.
- Operational states.
- Restrictions on unsupported fields.

JSON Schema Draft 2020-12 is used as the
machine-readable structural contract.

#### Reference Examples

Added four valid example records:

```text
examples/exploration.json
examples/boundary-control.json
examples/hybrid-reasoning.json
examples/unclassified.json
```

These examples demonstrate:

- Single-taxon exploration.
- Boundary-oriented reasoning.
- Multiple functional memberships.
- Multiple reasoning life forms.
- Reasoning lineage references.
- Preservation of unclassified states.

All examples are synthetic reference records
rather than empirical cognitive measurements.

#### Reference Validator

Added:

```text
scripts/validate.py
```

The reference validator implements the
26 validation rules defined by RTP v0.1.0.

Validation includes:

- JSON document validation.
- Required field validation.
- Taxonomy version consistency.
- Canonical kingdom validation.
- Canonical taxon validation.
- Registry integrity checks.
- Classification state consistency.
- Registered taxon membership.
- Duplicate classification detection.
- Primary-secondary overlap detection.
- Evidence structure validation.
- Environmental condition validation.
- Operational state validation.
- Direct lineage self-reference detection.
- Unsupported field detection.

Additional defensive checks include:

- Duplicate JSON key rejection.
- Non-standard JSON constant rejection.
- Required example file detection.
- Basic schema document consistency checks.

The reference validator uses the Python
standard library and requires no external
Python packages.

#### Internal Self-Tests

Added internal tests covering:

- Valid classified records.
- Valid ambiguous records.
- Valid unclassified records.
- Invalid classification states.
- Unregistered taxon identifiers.
- Duplicate taxon identifiers.
- Missing evidence.
- Invalid descriptive values.
- Registry membership violations.
- Unsupported taxonomy versions.
- Invalid lineage references.
- Unsupported record fields.

Negative tests verify that invalid records
are rejected by the expected validation rule.

#### Continuous Integration

Added:

```text
.github/workflows/validate.yml
```

GitHub Actions provides:

- Python 3.11 execution.
- Python syntax validation.
- JSON syntax validation.
- Registry validation.
- Example record validation.
- Internal self-test execution.
- Read-only repository permissions.
- Automatic validation on push and pull requests.
- Manual workflow execution.

### Verified

The initial GitHub Actions validation workflow
was reported as successfully completed.

The validation workflow covers:

- Five canonical kingdoms.
- Fifteen canonical taxa.
- Four reference example records.
- Classification state consistency.
- Registry integrity.
- Internal positive and negative tests.

Successful validation establishes structural
and semantic consistency within the scope
of the RTP reference validator.

It does not establish scientific validity,
classification accuracy, or evidence authenticity.

### Architecture Decisions

The following architectural distinctions
are established in this release:

- Classification is separate from execution.
- Classification is separate from authority.
- Classification is separate from intelligence ranking.
- Functional classification is separate from logical methods.
- Operational state is separate from functional classification.
- Taxonomy is separate from quantitative measurement.
- Observable evidence is separate from hidden cognitive processes.
- Multiple membership is not a classification inconsistency.
- Unclassified does not mean invalid.

### Research Concepts

Introduced the following conceptual research directions:

#### Reasoning Ecology

The study of complementary reasoning functions,
functional diversity, and reasoning populations.

#### Reasoning Seed Bank

The preservation of reusable reasoning structures
without requiring continuous execution.

#### Reasoning Ecology Metrics (REM)

A proposed independent measurement framework
for quantitative reasoning characteristics.

#### Reasoning Physiognomy

A proposed representation of the functional
composition of reasoning activities.

#### Reasoning Science

A broader proposed research framework connecting
reasoning classification, measurement, dynamics,
genealogy, ecology, and governance.

These concepts are research directions rather
than validated scientific theories.

### Security and Governance

- Classification records do not grant execution authority.
- Classification does not modify operational permissions.
- Classification does not override human governance.
- Hidden reasoning inspection is not required.
- External AI services are not required for validation.
- Core validation does not require network access.

### Known Limitations

- The taxonomy remains experimental.
- Classification boundaries are preliminary.
- The initial fifteen taxa are not exhaustive.
- Functional categories may overlap.
- Inter-rater agreement has not been established.
- Classification reproducibility remains unverified.
- Human-AI comparison validity remains unverified.
- Evidence authenticity is not independently verified.
- External lineage references are not resolved.
- Transitive lineage cycles are not detected.
- The reference validator is not a general-purpose
  JSON Schema validation engine.
- Automated quantitative classification is not implemented.

### Out of Scope

The following are intentionally excluded
from RTP v0.1.0:

- Automated reasoning classification.
- Numerical reasoning feature extraction.
- Metric normalization.
- Classification probability estimation.
- Dominant taxon detection.
- Reasoning ecosystem health assessment.
- Reasoning state dynamics.
- Autonomous taxonomy evolution.
- Automatic resource allocation.
- Automatic execution control.

These functions may be addressed through
independent future specifications.

---

## Future Research Directions

### RTP v0.2 — Classification Evaluation

Potential research topics:

- Classification boundary evaluation.
- Counterexample datasets.
- Inter-rater agreement.
- Classification reproducibility.
- Observation granularity.
- Analysis of ambiguous records.
- Analysis of unclassified records.

### RTP v0.3 — Taxonomy Evolution

Potential research topics:

- New taxon registration.
- Taxon revision procedures.
- Taxon subdivision and merger.
- Taxon deprecation.
- Historical classification preservation.
- Version compatibility.
- Classification migration.

### Independent Measurement Layer

Reasoning Ecology Metrics (REM) may introduce
a quantitative reasoning feature space:

```text
R = (D, C, A, B, G, E, L, I, AD)
```

Where:

- D: Divergence.
- C: Convergence.
- A: Abstraction.
- B: Boundary Dependence.
- G: Genealogical Dependence.
- E: Evaluation.
- L: Learning.
- I: Integration.
- AD: Adaptation Response.

Potential measurement functions include:

- Reasoning feature normalization.
- Functional classification scoring.
- Dominant taxon estimation.
- Reasoning physiognomy profiles.
- Reasoning composition analysis.

REM is intended to remain independent
of the RTP classification foundation.

Future development directions are subject
to research results and validation.

---

## Release Philosophy

> Classify observable reasoning.

> Preserve functional diversity.

> Preserve classification uncertainty.

> Separate description from authority.

> Understand reasoning before optimizing it.

---

Reasoning Taxonomy Protocol (RTP)

Version 0.1.0

Initial Experimental Release
