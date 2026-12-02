# Reasoning Taxonomy Protocol (RTP)

> Classify reasoning by its behavior, not by its subject.

**Version:** v0.1.0  
**Status:** Experimental Specification  
**License:** MIT (proposed)

---

## 1. Overview

Reasoning Taxonomy Protocol (RTP) is an experimental
functional classification framework for observable
reasoning activities.

Instead of classifying reasoning by academic discipline,
knowledge domain, or model architecture, RTP classifies
reasoning according to its observable functions,
strategies, characteristics, and ecological roles.

The protocol introduces five reasoning kingdoms,
fifteen initial reasoning taxa, and a multi-axis
classification structure.

RTP is intended to provide a common classification
vocabulary for humans, AI systems, reasoning agents,
and reasoning research frameworks.

RTP does not claim to represent an empirically
established taxonomy of cognition.

---

## 2. Background

Traditional AI evaluation often emphasizes:

- Accuracy
- Reasoning performance
- Execution speed
- Computational efficiency
- Benchmark scores

However, reasoning activities can differ fundamentally
in their functions.

Some reasoning activities explore unknown possibilities.

Others construct models, evaluate alternatives,
manage boundaries, or update existing structures.

A reasoning ecosystem may require multiple complementary
reasoning functions rather than a single dominant
form of intelligence.

RTP provides a foundation for describing such diversity.

---

## 3. Core Principles

### 3.1 Behavior First

Reasoning is classified according to observable
behavior rather than its subject matter.

### 3.2 Observable Evidence

Classification MUST be supported by observable evidence.

RTP does not require access to private model states
or hidden reasoning processes.

### 3.3 Multi-Axis Classification

Functional classification MUST remain distinct from
logical methods, execution strategies, environmental
conditions, and operational states.

### 3.4 Multiple Membership

A reasoning activity MAY exhibit characteristics
associated with multiple reasoning taxa.

### 3.5 Classification Uncertainty

Classification MUST NOT be forced when available
evidence is insufficient or ambiguous.

### 3.6 Extensibility

The taxonomy MAY evolve through the addition,
revision, subdivision, or deprecation of taxa.

### 3.7 Human Governance

RTP provides descriptive classification.

It does not grant execution authority, modify
operational permissions, or override human decisions.

---

## 4. Five Kingdom Model

RTP v0.1 introduces five functional kingdoms.

| Kingdom | Name | Primary Function |
|---|---|---|
| EXP | Exploria | Discovery and exploration |
| CON | Constructia | Structure formation |
| EVA | Evaluata | Evaluation and assessment |
| REG | Regulata | Reasoning regulation |
| EVO | Evolutia | Structural evolution |

```text
Reasoning Taxonomy
|
+-- Exploria
|   +-- Observation
|   +-- Analogia
|   +-- Divergence
|
+-- Constructia
|   +-- Modeling
|   +-- Integration
|   +-- Lineage
|
+-- Evaluata
|   +-- Comparison
|   +-- Optimization
|   +-- Risk
|
+-- Regulata
|   +-- Boundary
|   +-- Termination
|   +-- Priority
|
+-- Evolutia
    +-- Learning
    +-- Mutation
    +-- Adaptation
```

The five kingdoms represent functional categories.

They do not represent mutually exclusive biological
species or permanent identities of reasoning agents.

---

## 5. Initial Taxon Registry

### 5.1 Exploria

Exploria represents reasoning activities associated
with discovering unknown information, relationships,
and possibilities.

| Taxon ID | Name | Function |
|---|---|---|
| EXP-01 | Observation | Discovering observable patterns |
| EXP-02 | Analogia | Transferring relationships across domains |
| EXP-03 | Divergence | Generating alternative possibilities |

### 5.2 Constructia

Constructia represents reasoning activities associated
with forming and connecting structures.

| Taxon ID | Name | Function |
|---|---|---|
| CON-01 | Modeling | Constructing abstract representations |
| CON-02 | Integration | Connecting distinct knowledge structures |
| CON-03 | Lineage | Identifying origins and dependencies |

### 5.3 Evaluata

Evaluata represents reasoning activities associated
with assessing validity, utility, and risk.

| Taxon ID | Name | Function |
|---|---|---|
| EVA-01 | Comparison | Comparing alternatives |
| EVA-02 | Optimization | Improving objective satisfaction |
| EVA-03 | Risk | Identifying potential failure and harm |

### 5.4 Regulata

Regulata represents reasoning activities associated
with controlling and coordinating reasoning operations.

| Taxon ID | Name | Function |
|---|---|---|
| REG-01 | Boundary | Defining and maintaining constraints |
| REG-02 | Termination | Determining when reasoning should stop |
| REG-03 | Priority | Allocating attention and resources |

### 5.5 Evolutia

Evolutia represents reasoning activities associated
with updating reasoning structures.

| Taxon ID | Name | Function |
|---|---|---|
| EVO-01 | Learning | Updating structures through experience |
| EVO-02 | Mutation | Introducing novel structural variations |
| EVO-03 | Adaptation | Modifying structures in response to environmental change |

The initial registry is experimental and non-exhaustive.

---

## 6. Multi-Axis Classification

Reasoning activities MAY be described through
multiple independent descriptive axes.

| Axis | Description |
|---|---|
| Functional | What the reasoning activity does |
| Logic | Which logical methods are used |
| Strategy | How reasoning operations are organized |
| Life Form | How reasoning structures persist or are reused |
| Environment | Under which conditions reasoning operates |
| Lineage | Which structures or records it derives from |
| State | The current operational condition |

### Logical Methods

Examples include:

- deductive
- inductive
- abductive
- analogical

### Reasoning Strategies

Examples include:

- sequential
- parallel
- iterative
- branching
- boundary_first

### Reasoning Life Forms

Experimental descriptive labels include:

- ephemeral
- arboreal
- mycelial
- modular
- dormant

Life forms are structural metaphors.

They do not imply that reasoning systems are
biological organisms.

### Operational States

- active
- dormant
- suspended
- terminated

Operational state is independent of functional
classification.

---

## 7. Classification States

RTP defines three classification states.

| State | Description |
|---|---|
| classified | A primary taxon has been assigned based on evidence |
| ambiguous | Multiple plausible classifications remain unresolved |
| unclassified | Evidence is insufficient or no existing taxon applies |

Classification uncertainty MUST be preserved.

An unclassified reasoning activity is not necessarily
invalid, defective, or inferior.

Unknown reasoning characteristics MAY indicate
limitations in the observation process or taxonomy.

---

## 8. Classification Record

Example of a reasoning activity that defines boundaries
and constructs a mathematical representation.

```json
{
  "reasoning_id": "RT-001",
  "taxonomy_version": "0.1.0",
  "classification": {
    "status": "classified",
    "primary_taxon": "REG-01",
    "secondary_taxa": [
      "CON-01"
    ],
    "candidate_taxa": []
  },
  "logic": [
    "deductive"
  ],
  "strategy": [
    "iterative",
    "boundary_first"
  ],
  "life_form": [],
  "environment": {
    "resource_budget": "bounded",
    "human_governance": "required"
  },
  "lineage": [],
  "state": "terminated",
  "evidence": [
    {
      "type": "output",
      "description": "Explicitly defined the permitted exploration boundaries."
    },
    {
      "type": "artifact",
      "description": "Represented the constraints as a mathematical model."
    }
  ]
}
```

The primary taxon represents the principal observed
function of the reasoning activity.

Secondary taxa describe additional observed functions.

Primary classification does not imply superiority
over other reasoning taxa.

---

## 9. Classification Rules

The following consistency rules apply to RTP v0.1.

1. Every reasoning record MUST have a reasoning ID.

2. Every record MUST identify its taxonomy version.

3. All assigned taxon IDs MUST exist in the registry.

4. Primary and secondary taxa MUST NOT overlap.

5. Secondary and candidate taxa MUST NOT contain
   duplicate IDs.

6. A classified record MUST contain a primary taxon
   and at least one observable evidence entry.

7. An ambiguous record MUST contain at least two
   distinct candidate taxa and MUST NOT assign
   a primary taxon.

8. An unclassified record MUST NOT assign a
   primary taxon or secondary taxa.

9. Unresolved candidate taxa MUST NOT be counted
   as confirmed functional classifications.

10. Missing descriptive information MUST NOT be
    interpreted as evidence of absence.

Taxon IDs are stable identifiers within the
published registry.

Future registry revisions MUST NOT silently
repurpose existing taxon IDs.

---

## 10. Reasoning Ecological Roles

Different reasoning taxa MAY perform complementary
roles within a reasoning ecosystem.

```text
Exploria
    |
    v
Constructia
    |
    v
Evaluata
    |
    v
Evolutia

Regulata:
Boundary, priority, resource coordination,
and termination across reasoning activities.
```

This diagram illustrates one possible functional
relationship.

It does not prescribe a mandatory execution order.

Different environments MAY require different
functional compositions.

A healthy reasoning ecosystem is not necessarily
one in which every kingdom has equal representation.

RTP does not define ecological health thresholds
or optimal reasoning distributions.

---

## 11. Reasoning Seed Bank

Reasoning structures that are not currently active
MAY be preserved for future reuse.

```text
Active Reasoning
        |
        v
Preserved Structural Asset
        |
        v
Dormant Reasoning Structure
        |
        v
Environmental Change / New Question
        |
        v
Reactivation
```

This concept is referred to as a:

**Reasoning Seed Bank**

The objective is to preserve reasoning diversity
without requiring continuous execution.

Potential preservation mechanisms include:

- Git repositories
- Structural asset registries
- Reasoning skeletons
- Reusable concept objects
- Verified reasoning records

RTP provides classification vocabulary for such assets.

Storage, restoration, execution, and asset management
are outside the scope of RTP v0.1.

---

## 12. Relationship to Reasoning Ecology Metrics

RTP defines what reasoning taxa are.

Reasoning Ecology Metrics (REM) is a separate proposed
measurement framework intended to estimate observable
reasoning characteristics.

A candidate reasoning feature vector is:

```text
R = (D, C, A, B, G, E, L, I, AD)
```

| Symbol | Characteristic |
|---|---|
| D | Divergence |
| C | Convergence |
| A | Abstraction |
| B | Boundary Dependence |
| G | Genealogical Dependence |
| E | Evaluation |
| L | Learning |
| I | Integration |
| AD | Adaptation Response |

These characteristics MAY support future
evidence-based classification.

However, reasoning characteristics and reasoning
taxa are not equivalent.

A characteristic MAY contribute to multiple taxa.

```text
Observable Reasoning Activities
             |
             v
Reasoning Ecology Metrics
             |
             v
Reasoning Feature Vector
             |
             v
Candidate Classification
             |
             v
Reasoning Taxonomy Registry
```

RTP v0.1 does not implement:

- Numerical feature extraction
- Metric normalization
- Classification scoring
- Dominant taxon detection
- Reasoning physiognomy indices
- Automated classification

These functions belong to future measurement
and evaluation frameworks.

---

## 13. Relationship to Reasoning Science

RTP is intended to serve as a classification
foundation within the broader proposed field
of Reasoning Science.

| Research Domain | Primary Question |
|---|---|
| Reasoning Factorization | What constitutes reasoning? |
| Reasoning Taxonomy | What kinds of reasoning exist? |
| Reasoning Geometry | What forms does reasoning take? |
| Reasoning Topology | How are reasoning structures connected? |
| Reasoning Dynamics | How does reasoning change over time? |
| Reasoning Genealogy | Where does reasoning originate? |
| Reasoning Ecology | How do reasoning populations coexist? |
| Reasoning Ecology Metrics | How can reasoning characteristics be measured? |
| Reasoning Environmental Engineering | How can reasoning environments be designed? |
| Reasoning Economics | How does reasoning value circulate? |
| Reasoning Governance | How are reasoning boundaries and authority managed? |

These research domains are proposed conceptual
and engineering frameworks.

Their inclusion does not imply recognition as
established scientific disciplines.

---

## 14. Related Architecture Concepts

RTP is designed for potential interoperability
with independent reasoning protocols.

| Protocol | Potential Relationship |
|---|---|
| Concept Protocol | Shared concept definitions |
| Structural DNA | Structural descriptions |
| QuestionTube | Question origins and derivation |
| RZIP | Reasoning skeleton preservation |
| Structural Asset Protocol | Structural asset registration |
| Reasoning Topology Lab | Reasoning network analysis |
| Reasoning Resource Governance | Resource allocation |
| Cognitive Switchboard | Functional reasoning coordination |
| Reasoning Ecology Metrics | Quantitative classification support |

These relationships are architectural proposals.

RTP v0.1 does not require these protocols
as runtime dependencies.

---

## 15. Repository Structure

```text
reasoning-taxonomy/
|
+-- README.md
|
+-- specs/
|   +-- taxonomy-v0.1.md
|
+-- schemas/
|   +-- reasoning-taxon.schema.json
|
+-- registry/
|   +-- taxa.json
|
+-- examples/
|   +-- exploration.json
|   +-- boundary-control.json
|   +-- hybrid-reasoning.json
|   +-- unclassified.json
|
+-- scripts/
|   +-- validate.py
|
+-- .github/
    +-- workflows/
        +-- validate.yml
```

The repository is intended to remain compact,
independent, and specification-oriented.

---

## 16. Validation

The reference validator is intended to verify:

- JSON document validity
- Required classification fields
- Supported taxonomy version
- Registered taxon IDs
- Primary and secondary taxon consistency
- Duplicate taxon detection
- Classification state consistency
- Observable evidence requirements
- Supported operational states
- Example record consistency

After the reference implementation is available,
run validation using:

```bash
python scripts/validate.py
```

The proposed reference validator uses the
Python standard library.

The JSON Schema provides a machine-readable
structural contract.

The Python validator checks the supported structural
constraints and registry-dependent semantic rules.

It is not intended to implement a general-purpose
JSON Schema validation engine.

GitHub Actions is intended to run validation
automatically on supported repository events.

Successful validation demonstrates record consistency.

It does not demonstrate that a classification
is scientifically or empirically correct.

---

## 17. Scope of v0.1

### Included

- Five functional kingdoms
- Fifteen initial reasoning taxa
- Stable taxon identifiers
- Multi-axis classification
- Primary and secondary classifications
- Classification uncertainty
- Observable evidence
- Taxon registry
- Machine-readable schema
- Reference classification examples
- Lightweight validation
- Continuous integration configuration

### Excluded

- Automated reasoning classification
- Hidden reasoning inspection
- Numerical reasoning measurement
- Classification probability estimation
- Reasoning ecosystem health assessment
- Dynamic resource allocation
- Model performance ranking
- Autonomous reasoning modification
- Automatic taxonomy evolution

RTP v0.1 is a minimal classification foundation,
not a complete reasoning operating system.

---

## 18. Development Roadmap

### v0.1 — Classification Foundation

- Establish the initial taxonomy
- Define classification records
- Introduce the taxon registry
- Preserve classification uncertainty

### v0.2 — Classification Evaluation

- Evaluate classification boundaries
- Introduce counterexamples
- Study inter-rater agreement
- Investigate ambiguous classifications

### v0.3 — Taxonomy Evolution

- Taxon registration procedures
- Taxon revision and deprecation
- Version compatibility rules
- Classification migration

### Future Research

- Reasoning Ecology Metrics
- Reasoning Succession
- Reasoning Physiognomy
- Reasoning Seed Banks
- Reasoning Observatory
- Reasoning Environmental Engineering

Future versions are research candidates rather than
guaranteed implementation milestones.

---

## 19. Limitations

RTP v0.1 is an experimental classification proposal.

The initial kingdoms and taxa have not been
empirically validated as a comprehensive or
mutually exclusive taxonomy of cognition.

Important unresolved questions include:

- Classification reproducibility
- Inter-rater agreement
- Functional overlap between taxa
- Observation granularity
- Human and AI comparison validity
- Missing reasoning categories
- Environmental dependence
- Longitudinal classification stability

Observable outputs may not faithfully represent
the internal reasoning processes that produced them.

RTP MUST NOT be used to infer hidden cognitive
processes solely from classification records.

RTP also does not establish that one reasoning
taxon is universally superior to another.

---

## 20. Design Philosophy

The objective of RTP is not to maximize intelligence
through a single reasoning function.

It is to recognize the diversity of reasoning
activities and establish a foundation for their
observation, comparison, preservation, and coordination.

```text
Recognize diversity.
Classify observable behavior.
Preserve uncertainty.
Connect complementary functions.
Respect operational boundaries.
```

Reasoning diversity MAY be valuable even when
some reasoning structures are rarely activated.

Preservation does not require continuous execution.

Classification does not require central control.

---

## 21. License

MIT License is proposed for this repository.

The applicable license should be confirmed through
the repository's LICENSE file before publication.

---

## 22. Status

Experimental Specification

Version: v0.1.0

The specification is intended for research,
discussion, structural comparison, and future
empirical validation.

---

> Before increasing intelligence,
> understand the diversity of reasoning.

> Before optimizing reasoning,
> identify which reasoning is needed.

**Reasoning Taxonomy Protocol (RTP)**

A foundation for observable reasoning diversity.
