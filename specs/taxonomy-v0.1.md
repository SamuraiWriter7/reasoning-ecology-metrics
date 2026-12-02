# Reasoning Taxonomy Protocol Specification

## RTP v0.1.0

| Property | Value |
|---|---|
| Protocol | Reasoning Taxonomy Protocol |
| Abbreviation | RTP |
| Version | 0.1.0 |
| Status | Experimental |
| Specification Type | Functional Classification Protocol |
| Classification Model | Five Kingdoms, Fifteen Taxa |

---

## 1. Purpose

Reasoning Taxonomy Protocol (RTP) defines a
machine-readable functional classification system
for observable reasoning activities.

The purpose of RTP is to establish a common vocabulary
for describing reasoning diversity across humans,
AI systems, reasoning agents, and knowledge systems.

RTP classifies reasoning according to its observable
functions rather than its subject matter, implementation,
model architecture, or computational performance.

RTP provides a foundation for:

- Reasoning classification
- Structural comparison
- Reasoning genealogy
- Reasoning ecology
- Reasoning asset preservation
- Future quantitative measurement
- Interoperability between reasoning protocols

RTP is an experimental engineering specification.

It does not represent an empirically established
taxonomy of human or artificial cognition.

---

## 2. Normative Language

The following terms indicate requirement levels.

| Term | Meaning |
|---|---|
| MUST | Mandatory requirement |
| MUST NOT | Mandatory prohibition |
| SHOULD | Recommended requirement |
| SHOULD NOT | Recommended avoidance |
| MAY | Optional behavior |

These terms apply to RTP-compatible records,
registries, and validation implementations.

---

## 3. Fundamental Definitions

### 3.1 Reasoning Activity

A reasoning activity is an identifiable unit of
observable activity associated with discovery,
construction, evaluation, regulation, or structural
evolution.

A reasoning activity MAY originate from:

- A human
- An AI system
- An AI agent
- A human-AI collaboration
- A multi-agent system
- A documented reasoning workflow

RTP classifies activities rather than permanent
identities of reasoning actors.

An actor MAY perform multiple reasoning activities
belonging to different taxa.

### 3.2 Reasoning Taxon

A reasoning taxon is a registered functional
classification category.

Each taxon defines:

- A stable identifier
- A parent kingdom
- A canonical name
- A functional definition
- Observable classification indicators
- Classification boundaries

### 3.3 Reasoning Kingdom

A reasoning kingdom is a high-level functional
group containing related reasoning taxa.

RTP v0.1 defines five kingdoms.

### 3.4 Observable Evidence

Observable evidence is information available
for external examination.

Examples include:

- Published outputs
- Execution records
- Structured artifacts
- Verification results
- Documented observations
- Recorded state transitions

Observable evidence MUST NOT require access
to hidden reasoning processes.

A classification describes what the available
evidence supports.

It does not establish the complete internal process
that produced the evidence.

### 3.5 Classification Unit

A classification unit is the bounded reasoning
activity represented by a reasoning record.

A classification unit MAY represent:

- A single reasoning operation
- A documented reasoning episode
- A bounded design activity
- A verification procedure
- A structural update

Classification units SHOULD be sufficiently specific
to support meaningful classification.

An entire actor MUST NOT be treated as a permanent
reasoning taxon.

---

## 4. Core Principles

### 4.1 Behavior First

Reasoning activities MUST be classified according
to observable functions.

Knowledge domains alone MUST NOT determine
functional classification.

### 4.2 Evidence First

Confirmed classifications MUST be supported
by observable evidence.

### 4.3 Functional Independence

Functional classification MUST remain distinct from:

- Logical methods
- Reasoning strategies
- Life forms
- Environmental conditions
- Genealogical relationships
- Operational states

### 4.4 Multiple Membership

A reasoning activity MAY belong to multiple taxa.

Multiple membership MUST be represented explicitly.

### 4.5 Uncertainty Preservation

Classification uncertainty MUST NOT be concealed
through forced classification.

### 4.6 Identifier Stability

Published taxon identifiers MUST NOT be silently
reassigned to unrelated functional definitions.

### 4.7 Human Governance

RTP is descriptive rather than authoritative.

Classification MUST NOT independently grant
permissions, initiate execution, modify resources,
or override human governance.

### 4.8 Scientific Neutrality

No reasoning kingdom or taxon is universally superior.

The suitability of a reasoning activity depends
on its purpose and environment.

---

## 5. Taxonomy Architecture

RTP v0.1 defines five functional kingdoms
and fifteen initial reasoning taxa.

```text
Reasoning Taxonomy
|
+-- EXP: Exploria
|   +-- EXP-01: Observation
|   +-- EXP-02: Analogia
|   +-- EXP-03: Divergence
|
+-- CON: Constructia
|   +-- CON-01: Modeling
|   +-- CON-02: Integration
|   +-- CON-03: Lineage
|
+-- EVA: Evaluata
|   +-- EVA-01: Comparison
|   +-- EVA-02: Optimization
|   +-- EVA-03: Risk
|
+-- REG: Regulata
|   +-- REG-01: Boundary
|   +-- REG-02: Termination
|   +-- REG-03: Priority
|
+-- EVO: Evolutia
    +-- EVO-01: Learning
    +-- EVO-02: Mutation
    +-- EVO-03: Adaptation
```

The hierarchy defines functional relationships.

It MUST NOT be interpreted as an exclusive
biological taxonomy or an evolutionary tree.

---

## 6. Kingdom Definitions

| Kingdom ID | Name | Functional Domain |
|---|---|---|
| EXP | Exploria | Discovery and exploration |
| CON | Constructia | Structure formation |
| EVA | Evaluata | Evaluation and assessment |
| REG | Regulata | Reasoning regulation |
| EVO | Evolutia | Structural evolution |

Each registered taxon MUST belong to exactly
one kingdom within RTP v0.1.

A reasoning activity MAY receive classifications
from multiple kingdoms.

---

## 7. Exploria

### Kingdom ID: EXP

Exploria represents reasoning activities primarily
associated with discovering information, patterns,
relationships, or alternative possibilities.

### 7.1 Observation

| Property | Value |
|---|---|
| Taxon ID | EXP-01 |
| Canonical Name | Observation |
| Kingdom | Exploria |

#### Definition

Reasoning activity that identifies observable
information, patterns, relationships, or phenomena.

#### Observable Indicators

- Pattern identification
- Anomaly discovery
- Information extraction
- Identification of previously unnoticed relationships

#### Classification Boundary

Simple data storage or transmission without
observable identification or interpretation SHOULD
NOT be classified as Observation.

---

### 7.2 Analogia

| Property | Value |
|---|---|
| Taxon ID | EXP-02 |
| Canonical Name | Analogia |
| Kingdom | Exploria |

#### Definition

Reasoning activity that transfers or compares
structural relationships between distinct domains
or contexts to generate understanding or hypotheses.

#### Observable Indicators

- Cross-domain mapping
- Structural correspondence
- Analogical hypothesis generation
- Transfer of explanatory patterns

#### Classification Boundary

Superficial similarity without an identifiable
structural correspondence SHOULD NOT be treated
as sufficient evidence.

---

### 7.3 Divergence

| Property | Value |
|---|---|
| Taxon ID | EXP-03 |
| Canonical Name | Divergence |
| Kingdom | Exploria |

#### Definition

Reasoning activity that expands the available
set of hypotheses, alternatives, or solution paths.

#### Observable Indicators

- Generation of alternative hypotheses
- Expansion of candidate solutions
- Exploration of multiple possibilities
- Creation of alternative problem formulations

#### Classification Boundary

Repeated generation of substantially equivalent
outputs does not necessarily constitute meaningful
divergence.

---

## 8. Constructia

### Kingdom ID: CON

Constructia represents reasoning activities primarily
associated with forming, organizing, and connecting
knowledge structures.

### 8.1 Modeling

| Property | Value |
|---|---|
| Taxon ID | CON-01 |
| Canonical Name | Modeling |
| Kingdom | Constructia |

#### Definition

Reasoning activity that represents information,
relationships, or phenomena through an organized
conceptual, mathematical, computational, or
architectural structure.

#### Observable Indicators

- Conceptual model construction
- Mathematical formulation
- System architecture design
- Structural abstraction

#### Classification Boundary

Simple repetition or restatement of information
without identifiable structural representation
SHOULD NOT be classified as Modeling.

---

### 8.2 Integration

| Property | Value |
|---|---|
| Taxon ID | CON-02 |
| Canonical Name | Integration |
| Kingdom | Constructia |

#### Definition

Reasoning activity that establishes meaningful
connections between previously distinct knowledge
structures, concepts, or functional components.

#### Observable Indicators

- Cross-domain synthesis
- Conceptual unification
- Interface definition
- Integration of independent structures
- Construction of shared frameworks

#### Classification Boundary

A collection of unrelated references is not
sufficient evidence of Integration.

An identifiable relationship or connecting
structure SHOULD be present.

---

### 8.3 Lineage

| Property | Value |
|---|---|
| Taxon ID | CON-03 |
| Canonical Name | Lineage |
| Kingdom | Constructia |

#### Definition

Reasoning activity that identifies, reconstructs,
or organizes origins, dependencies, derivations,
and inheritance relationships.

#### Observable Indicators

- Origin identification
- Dependency reconstruction
- Derivation analysis
- Genealogical mapping
- Provenance organization

#### Classification Boundary

Simple citation without analysis of relationships
does not necessarily constitute Lineage.

---

## 9. Evaluata

### Kingdom ID: EVA

Evaluata represents reasoning activities primarily
associated with assessing validity, suitability,
utility, performance, or risk.

### 9.1 Comparison

| Property | Value |
|---|---|
| Taxon ID | EVA-01 |
| Canonical Name | Comparison |
| Kingdom | Evaluata |

#### Definition

Reasoning activity that evaluates similarities,
differences, advantages, or disadvantages between
two or more alternatives using identifiable criteria.

#### Observable Indicators

- Alternative comparison
- Trade-off analysis
- Criterion-based assessment
- Comparative verification

#### Classification Boundary

A simple enumeration of alternatives without
comparative criteria is not sufficient evidence.

---

### 9.2 Optimization

| Property | Value |
|---|---|
| Taxon ID | EVA-02 |
| Canonical Name | Optimization |
| Kingdom | Evaluata |

#### Definition

Reasoning activity that evaluates alternatives
or adjustments with respect to an identifiable
objective and applicable constraints.

#### Observable Indicators

- Objective-based improvement
- Resource efficiency analysis
- Parameter selection
- Constraint-aware solution comparison

#### Classification Boundary

A claim that a solution is better without an
identifiable objective or assessment basis
is insufficient evidence.

Optimization does not imply that a global
optimum has been established.

---

### 9.3 Risk

| Property | Value |
|---|---|
| Taxon ID | EVA-03 |
| Canonical Name | Risk |
| Kingdom | Evaluata |

#### Definition

Reasoning activity that identifies or evaluates
potential failures, uncertainties, vulnerabilities,
hazards, or adverse consequences.

#### Observable Indicators

- Failure analysis
- Risk identification
- Counterexample evaluation
- Vulnerability assessment
- Consequence analysis

#### Classification Boundary

Risk identification does not automatically
constitute boundary enforcement.

When an activity both evaluates risk and establishes
operational constraints, multiple classification
MAY be appropriate.

---

## 10. Regulata

### Kingdom ID: REG

Regulata represents reasoning activities primarily
associated with managing the boundaries, priorities,
resources, and continuation of reasoning operations.

### 10.1 Boundary

| Property | Value |
|---|---|
| Taxon ID | REG-01 |
| Canonical Name | Boundary |
| Kingdom | Regulata |

#### Definition

Reasoning activity that identifies, establishes,
maintains, or evaluates permitted limits on
reasoning or execution.

#### Observable Indicators

- Constraint definition
- Exploration boundary identification
- Permission analysis
- Scope restriction
- Boundary violation detection

#### Classification Boundary

Mentioning a constraint without examining or
applying its operational significance is not
sufficient evidence.

RTP classification does not itself enforce
the identified boundary.

---

### 10.2 Termination

| Property | Value |
|---|---|
| Taxon ID | REG-02 |
| Canonical Name | Termination |
| Kingdom | Regulata |

#### Definition

Reasoning activity that determines whether
a reasoning process should stop, pause, or
return control to an authorized actor.

#### Observable Indicators

- Completion condition evaluation
- Resource exhaustion assessment
- Stop-condition identification
- Detection of unnecessary continuation
- Decision to suspend further reasoning

#### Classification Boundary

An activity ending without an observable
termination assessment does not necessarily
belong to this taxon.

The operational state `terminated` alone
is not sufficient evidence of REG-02.

---

### 10.3 Priority

| Property | Value |
|---|---|
| Taxon ID | REG-03 |
| Canonical Name | Priority |
| Kingdom | Regulata |

#### Definition

Reasoning activity that determines the relative
importance, ordering, or allocation of attention
and resources among reasoning objectives.

#### Observable Indicators

- Task prioritization
- Attention allocation
- Reasoning budget planning
- Exploration scheduling
- Resource distribution decisions

#### Classification Boundary

Listing tasks without establishing an order,
importance, or resource relationship is not
sufficient evidence.

---

## 11. Evolutia

### Kingdom ID: EVO

Evolutia represents reasoning activities primarily
associated with modifying existing knowledge,
strategies, or reasoning structures.

### 11.1 Learning

| Property | Value |
|---|---|
| Taxon ID | EVO-01 |
| Canonical Name | Learning |
| Kingdom | Evolutia |

#### Definition

Reasoning activity that updates an identifiable
knowledge or reasoning structure based on
experience, evidence, or feedback.

#### Observable Indicators

- Evidence-based revision
- Correction of previous assumptions
- Updating documented knowledge
- Modification based on verification results

#### Classification Boundary

Receiving new information does not establish
that learning has occurred.

An observable update SHOULD be identifiable.

This taxon does not imply that an AI model's
internal parameters have been modified.

---

### 11.2 Mutation

| Property | Value |
|---|---|
| Taxon ID | EVO-02 |
| Canonical Name | Mutation |
| Kingdom | Evolutia |

#### Definition

Reasoning activity that introduces an identifiable
structural variation into an existing reasoning
framework, model, or knowledge structure.

#### Observable Indicators

- Introduction of new structural components
- Modification of existing relationships
- Alternative architectural forms
- Creation of identifiable structural variants

#### Classification Boundary

A newly generated idea without an identifiable
relationship to an existing structure SHOULD
be considered for Divergence rather than Mutation.

Mutation is used as a structural metaphor.

It does not imply biological mutation.

---

### 11.3 Adaptation

| Property | Value |
|---|---|
| Taxon ID | EVO-03 |
| Canonical Name | Adaptation |
| Kingdom | Evolutia |

#### Definition

Reasoning activity that modifies an identifiable
structure or strategy in response to a change
in environmental conditions or requirements.

#### Observable Indicators

- Strategy modification after environmental change
- Structural adjustment to new constraints
- Context-dependent reconfiguration
- Revision following changed requirements

#### Classification Boundary

A structural change without an identifiable
environmental trigger does not necessarily
constitute Adaptation.

Adaptation does not imply that the resulting
structure is objectively superior.

---

## 12. Classification Boundary Model

Some reasoning taxa have overlapping
observable characteristics.

RTP resolves these overlaps through functional
distinctions rather than mandatory exclusion.

| Taxa | Functional Distinction |
|---|---|
| EXP-02 / CON-02 | Analogy transfers relationships; integration connects structures |
| EXP-03 / EVO-02 | Divergence expands possibilities; mutation modifies an existing structure |
| CON-01 / REG-01 | Modeling represents structures; boundary reasoning establishes or examines limits |
| CON-03 / EVO-01 | Lineage identifies inheritance; learning updates structures |
| EVA-02 / REG-03 | Optimization evaluates objective satisfaction; priority regulates ordering or allocation |
| EVA-03 / REG-01 | Risk evaluates adverse outcomes; boundary reasoning manages permitted limits |
| EVO-01 / EVO-03 | Learning responds to evidence or experience; adaptation responds to environmental change |

These distinctions are initial classification
guidelines rather than empirically validated
decision boundaries.

When multiple functions are observable,
multiple membership MAY be assigned.

When the principal function cannot be determined,
the classification SHOULD remain ambiguous.

---

## 13. Multi-Axis Classification

RTP defines seven descriptive axes.

| Axis | Record Field |
|---|---|
| Functional Classification | classification |
| Logical Method | logic |
| Reasoning Strategy | strategy |
| Reasoning Life Form | life_form |
| Reasoning Environment | environment |
| Reasoning Lineage | lineage |
| Operational State | state |

These axes are descriptively distinct.

RTP does not assume statistical or mathematical
independence between them.

---

## 14. Logical Methods

The `logic` field describes observable logical
methods associated with a reasoning activity.

Initial supported values:

| Value | Description |
|---|---|
| deductive | Derivation from premises |
| inductive | Generalization from observations |
| abductive | Generation of explanatory hypotheses |
| analogical | Transfer of structural correspondence |

Multiple values MAY be assigned.

An empty array indicates that no logical
method has been recorded.

An empty array MUST NOT be interpreted
as proof that no logical method was used.

---

## 15. Reasoning Strategies

The `strategy` field describes the observable
organization of reasoning operations.

Initial supported values:

| Value | Description |
|---|---|
| sequential | Ordered reasoning operations |
| parallel | Concurrent or independent reasoning paths |
| iterative | Repeated refinement |
| branching | Conditional or alternative paths |
| boundary_first | Establishing constraints before exploration |

Multiple strategies MAY be recorded.

Strategies MUST NOT be interpreted as
functional taxa.

---

## 16. Reasoning Life Forms

The `life_form` field describes experimental
structural persistence and reuse patterns.

| Value | Description |
|---|---|
| ephemeral | Temporary reasoning structure |
| arboreal | Hierarchically organized structure |
| mycelial | Network-oriented reusable structure |
| modular | Separable and reusable components |
| dormant | Preserved structure available for possible reactivation |

Life forms are structural metaphors.

They do not imply biological existence,
consciousness, or autonomous reproduction.

Multiple life forms MAY be recorded.

The life form `dormant` describes a structural
preservation pattern.

The operational state `dormant` describes
current inactivity.

These meanings MUST remain distinct.

---

## 17. Reasoning Environment

The `environment` field records selected
conditions under which reasoning occurs.

### 17.1 Resource Budget

Field:

```text
resource_budget
```

Supported values:

| Value | Meaning |
|---|---|
| bounded | Explicit resource limits are documented |
| unbounded | No explicit application-level budget is defined |
| unknown | Resource conditions are unknown |

The value `unbounded` MUST NOT be interpreted
as a claim that physical resources are unlimited.

### 17.2 Human Governance

Field:

```text
human_governance
```

Supported values:

| Value | Meaning |
|---|---|
| required | Human authorization or oversight is required |
| optional | Human oversight is optional |
| unknown | Governance conditions are not established |

These values describe documented environmental
conditions.

They do not modify actual permissions.

---

## 18. Reasoning Lineage

The `lineage` field records identifiers of
related predecessor structures or reasoning records.

Example:

```json
[
  "RT-0001",
  "RT-0002"
]
```

Lineage entries MUST be non-empty strings.

Duplicate lineage entries MUST NOT occur.

A record MUST NOT directly reference its own
reasoning ID as a predecessor.

An empty lineage array means that no predecessor
references have been recorded.

It does not establish that the reasoning activity
has no historical origin.

External lineage resolution, transitive cycle
detection, and provenance verification are outside
the mandatory scope of RTP v0.1.

---

## 19. Operational States

The `state` field describes the operational
condition of the recorded reasoning activity.

| State | Description |
|---|---|
| active | Reasoning activity is currently operating |
| dormant | Structure is inactive and preserved for possible reactivation |
| suspended | Activity is temporarily paused |
| terminated | Activity has ended |

Operational states are independent of
classification status.

A terminated activity MAY remain classified.

A dormant activity MAY belong to any kingdom.

RTP records operational states.

RTP does not implement a state-transition
controller.

---

## 20. Classification Status

RTP defines three classification statuses.

```text
classified
ambiguous
unclassified
```

### 20.1 Classified

A reasoning activity is classified when
observable evidence supports the assignment
of a primary taxon.

Requirements:

- `primary_taxon` MUST contain a registered taxon ID.
- `secondary_taxa` MAY contain additional registered IDs.
- `candidate_taxa` MUST be empty.
- `evidence` MUST contain at least one entry.

### 20.2 Ambiguous

A reasoning activity is ambiguous when two
or more plausible functional classifications
remain unresolved.

Requirements:

- `primary_taxon` MUST be null.
- `secondary_taxa` MUST be empty.
- `candidate_taxa` MUST contain at least two distinct registered IDs.
- `evidence` MUST contain at least one entry.

Candidate taxa are provisional classifications.

They MUST NOT be counted as confirmed
functional membership.

### 20.3 Unclassified

A reasoning activity is unclassified when
available evidence is insufficient or the
current taxonomy does not provide a suitable
classification.

Requirements:

- `primary_taxon` MUST be null.
- `secondary_taxa` MUST be empty.
- `candidate_taxa` MUST be empty.
- `evidence` MAY be empty.

An unclassified activity MUST NOT be treated
as invalid solely because it lacks classification.

---

## 21. Classification Membership

### 21.1 Primary Taxon

The primary taxon represents the principal
observed function of a reasoning activity.

A classified record MUST contain exactly
one primary taxon.

The primary taxon does not indicate superior
importance within the entire reasoning ecosystem.

### 21.2 Secondary Taxa

Secondary taxa represent additional observed
functions associated with the same activity.

Secondary taxon IDs MUST be registered.

Duplicate IDs MUST NOT occur.

The primary taxon MUST NOT appear in
the secondary taxa array.

### 21.3 Candidate Taxa

Candidate taxa represent unresolved
classification alternatives.

Candidate taxa MUST NOT be treated as
secondary or confirmed classifications.

### 21.4 Multiple Kingdom Membership

Primary and secondary taxa MAY belong
to different kingdoms.

Example:

```json
{
  "status": "classified",
  "primary_taxon": "REG-01",
  "secondary_taxa": [
    "CON-01",
    "CON-02"
  ],
  "candidate_taxa": []
}
```

This example represents boundary-oriented
reasoning with additional modeling and
integration functions.

---

## 22. Classification Procedure

An RTP-compatible classification procedure
SHOULD follow these conceptual steps.

```text
Identify Classification Unit
            |
            v
Collect Observable Evidence
            |
            v
Identify Functional Characteristics
            |
            v
Consult Taxon Registry
            |
            v
Evaluate Classification Boundaries
            |
            v
Determine Classification Status
            |
            v
Assign Taxa Where Supported
            |
            v
Record Additional Descriptive Axes
            |
            v
Validate Record
```

Classification MUST remain limited to
the available evidence.

If the evidence supports multiple complementary
functions, primary and secondary membership
MAY be assigned.

If plausible principal functions cannot be
distinguished, the record SHOULD be ambiguous.

If no classification is adequately supported,
the record SHOULD be unclassified.

RTP does not require automated classification.

---

## 23. Evidence Model

Each evidence entry contains:

| Field | Type | Required |
|---|---|---|
| type | string | Yes |
| description | string | Yes |

Supported evidence types:

| Type | Description |
|---|---|
| observation | Documented external observation |
| output | Observable reasoning output |
| artifact | Produced structural artifact |
| execution_log | Recorded execution event |
| validation | Verification or test result |
| state_transition | Recorded operational state change |

Example:

```json
{
  "type": "artifact",
  "description": "Constructed a mathematical representation of the permitted exploration boundaries."
}
```

Evidence descriptions MUST contain
non-whitespace content.

Evidence SHOULD identify concrete
observable characteristics.

Evidence MUST NOT be fabricated.

The existence of an evidence entry does not
independently establish that its description
is accurate or sufficient.

Automated validation checks structural
consistency rather than evidential truth.

---

## 24. Classification Record Structure

Each RTP record MUST be represented
as a JSON object.

Required top-level fields:

| Field | Type |
|---|---|
| reasoning_id | string |
| taxonomy_version | string |
| classification | object |
| logic | array |
| strategy | array |
| life_form | array |
| environment | object |
| lineage | array |
| state | string |
| evidence | array |

All fields MUST be present.

Descriptive arrays MAY be empty where
permitted by this specification.

Unknown environmental information MUST
be represented using supported `unknown`
values.

Additional top-level fields are not supported
by the RTP v0.1 core record format.

---

## 25. Identifier Requirements

### 25.1 Reasoning Identifier

The `reasoning_id` field identifies the
recorded reasoning activity.

It MUST contain a non-empty string.

It SHOULD remain stable within the
record's namespace or dataset.

Examples:

```text
RT-001
RT-002
RT-BOUNDARY-001
```

RTP v0.1 does not define a global identifier
allocation service.

### 25.2 Kingdom Identifier

Kingdom identifiers consist of three
uppercase ASCII letters.

Supported values:

```text
EXP
CON
EVA
REG
EVO
```

### 25.3 Taxon Identifier

Taxon identifiers use the following structure:

```text
<KINGDOM-ID>-<NUMBER>
```

Example:

```text
REG-01
```

Initial identifier pattern:

```regex
^(EXP|CON|EVA|REG|EVO)-[0-9]{2}$
```

Matching the pattern alone is insufficient.

Every assigned taxon ID MUST exist
in the applicable registry.

### 25.4 Version Identifier

RTP v0.1 records MUST use:

```json
"taxonomy_version": "0.1.0"
```

Validators MUST reject unsupported
taxonomy versions.

---

## 26. Taxon Registry

The canonical registry is located at:

```text
registry/taxa.json
```

The registry MUST define:

- Taxonomy version
- Registered kingdoms
- Registered reasoning taxa

The registry root object contains:

```text
taxonomy_version
kingdoms
taxa
```

### 26.1 Kingdom Registry Entry

Required fields:

```text
kingdom_id
name
description
```

Example:

```json
{
  "kingdom_id": "REG",
  "name": "Regulata",
  "description": "Reasoning regulation."
}
```

### 26.2 Taxon Registry Entry

Required fields:

```text
taxon_id
kingdom_id
name
definition
indicators
boundary
```

Example:

```json
{
  "taxon_id": "REG-01",
  "kingdom_id": "REG",
  "name": "Boundary",
  "definition": "Reasoning activity that identifies, establishes, maintains, or evaluates permitted limits.",
  "indicators": [
    "Constraint definition",
    "Exploration boundary identification"
  ],
  "boundary": "Mentioning a constraint alone is insufficient."
}
```

### 26.3 Registry Integrity

The following conditions MUST hold:

1. Kingdom IDs are unique.
2. Taxon IDs are unique.
3. Every taxon references a registered kingdom.
4. The taxon ID prefix matches its kingdom ID.
5. Registry definitions contain non-whitespace content.
6. Every taxon contains at least one observable indicator.
7. The registry version matches the supported taxonomy version.

The canonical v0.1.0 registry MUST contain
the five kingdoms and fifteen taxa defined
in this specification.

---

## 27. Valid Classification Example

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
      "description": "Defined explicit permitted exploration boundaries."
    },
    {
      "type": "artifact",
      "description": "Represented the constraints using a mathematical model."
    }
  ]
}
```

This record describes boundary reasoning
with a secondary modeling function.

It does not establish the internal
reasoning mechanism of the actor.

---

## 28. Ambiguous Classification Example

```json
{
  "reasoning_id": "RT-002",
  "taxonomy_version": "0.1.0",
  "classification": {
    "status": "ambiguous",
    "primary_taxon": null,
    "secondary_taxa": [],
    "candidate_taxa": [
      "EXP-02",
      "CON-02"
    ]
  },
  "logic": [],
  "strategy": [],
  "life_form": [],
  "environment": {
    "resource_budget": "unknown",
    "human_governance": "unknown"
  },
  "lineage": [],
  "state": "terminated",
  "evidence": [
    {
      "type": "output",
      "description": "Identified relationships between two knowledge domains, but the available record does not establish whether analogical transfer or structural integration was the principal function."
    }
  ]
}
```

This record preserves unresolved
classification alternatives.

---

## 29. Unclassified Example

```json
{
  "reasoning_id": "RT-003",
  "taxonomy_version": "0.1.0",
  "classification": {
    "status": "unclassified",
    "primary_taxon": null,
    "secondary_taxa": [],
    "candidate_taxa": []
  },
  "logic": [],
  "strategy": [],
  "life_form": [],
  "environment": {
    "resource_budget": "unknown",
    "human_governance": "unknown"
  },
  "lineage": [],
  "state": "terminated",
  "evidence": []
}
```

This record is structurally valid.

The absence of classification is
explicitly preserved.

---

## 30. Validation Requirements

An RTP reference validator MUST check:

| Rule ID | Requirement |
|---|---|
| RTP-V001 | Valid JSON object |
| RTP-V002 | Required top-level fields |
| RTP-V003 | Non-empty reasoning identifier |
| RTP-V004 | Supported taxonomy version |
| RTP-V005 | Valid classification status |
| RTP-V006 | Registered primary taxon |
| RTP-V007 | Registered secondary taxa |
| RTP-V008 | Registered candidate taxa |
| RTP-V009 | No duplicate secondary taxa |
| RTP-V010 | No duplicate candidate taxa |
| RTP-V011 | No primary-secondary overlap |
| RTP-V012 | Classification status consistency |
| RTP-V013 | Required observable evidence |
| RTP-V014 | Supported logical methods |
| RTP-V015 | Supported reasoning strategies |
| RTP-V016 | Supported reasoning life forms |
| RTP-V017 | Valid environment object |
| RTP-V018 | Valid operational state |
| RTP-V019 | Valid evidence structure |
| RTP-V020 | Valid lineage references |
| RTP-V021 | Registry identifier integrity |
| RTP-V022 | Registry kingdom membership |
| RTP-V023 | Registry version consistency |
| RTP-V024 | No unsupported core record fields |
| RTP-V025 | Canonical registry membership |
| RTP-V026 | No duplicate descriptive axis values |

The validator MUST apply status-dependent
requirements when evaluating classifications.

A null primary taxon is valid for
ambiguous and unclassified records.

### 30.1 Validation Success

A valid record SHOULD produce:

```text
PASS
```

### 30.2 Validation Failure

An invalid record SHOULD produce:

```text
FAIL
```

A failure result SHOULD include:

- Record location
- Applicable validation rule
- Human-readable error description

### 30.3 Validation Scope

Validation establishes:

- Structural consistency
- Registry consistency
- Classification status consistency

Validation does not establish:

- Classification truth
- Evidence authenticity
- Cognitive validity
- Scientific reproducibility
- Reasoning quality
- Model intelligence

A structurally valid record MAY still contain
an incorrect human or automated classification.

---

## 31. Invalid Classification Conditions

A record MUST fail validation when:

- A required field is missing.
- A taxon ID does not exist in the registry.
- A primary taxon also appears as a secondary taxon.
- A taxon array contains duplicate IDs.
- A descriptive classification array contains duplicate values.
- A classified record has no primary taxon.
- A classified record has unresolved candidate taxa.
- A classified record has no evidence.
- An ambiguous record assigns confirmed taxa.
- An ambiguous record has fewer than two candidate taxa.
- An ambiguous record has no evidence.
- An unclassified record assigns any taxa.
- An unsupported operational state is used.
- An unsupported taxonomy version is used.
- An evidence description is empty.
- A lineage entry directly references the record itself.
- An unsupported core record field is present.

These conditions do not exhaust every
possible scientific classification error.

---

## 32. Reasoning Ecological Composition

RTP classification records MAY be used
to study reasoning populations.

Potential observations include:

- Kingdom representation
- Taxon representation
- Functional diversity
- Multiple membership
- Functional relationships
- Operational state distributions

Different counting methods MAY produce
different population distributions.

For example:

```text
Primary membership counting
All confirmed membership counting
Fractional membership counting
Activity-duration weighting
```

A reporting system SHOULD disclose
the counting method used.

Ambiguous and unclassified records
SHOULD be reported separately.

Candidate taxa MUST NOT be counted
as confirmed membership.

RTP v0.1 does not define ecological
health scores, optimal distributions,
or population weighting formulas.

---

## 33. Reasoning Seed Bank

RTP MAY classify reasoning structures
preserved for future use.

```text
Observable Reasoning
         |
         v
Classification
         |
         v
Structural Preservation
         |
         v
Dormant Reasoning Asset
         |
         v
Possible Reactivation
```

This architectural concept is referred
to as a Reasoning Seed Bank.

Preservation of reasoning structures
does not require continuous execution.

RTP provides descriptive classification.

Storage, restoration, compatibility
verification, and reactivation authority
remain outside the core protocol.

A preserved reasoning structure MUST NOT
be assumed to remain valid indefinitely.

---

## 34. Relationship to Reasoning Ecology Metrics

Reasoning Ecology Metrics (REM) is a
separate proposed measurement framework.

A candidate feature vector is:

```text
R = (D, C, A, B, G, E, L, I, AD)
```

Where:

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

RTP defines functional categories.

REM MAY provide quantitative observations
that support classification.

A feature dimension MUST NOT automatically
be treated as equivalent to a reasoning taxon.

```text
Observable Evidence
         |
         v
Quantitative Measurement (REM)
         |
         v
Candidate Functional Classification
         |
         v
Registered Taxa (RTP)
```

RTP v0.1 does not require REM as
a runtime dependency.

The following remain outside RTP:

- Numerical feature extraction
- Metric normalization
- Taxon scoring functions
- Dominance thresholds
- Classification confidence estimation
- Physiognomy indices
- Dynamic state measurement

---

## 35. Taxonomy Evolution

The initial taxonomy is not assumed
to be complete.

Future versions MAY introduce:

- New kingdoms
- New taxa
- Taxon subdivisions
- Taxon mergers
- Definition revisions
- Taxon deprecation
- Classification migration

Published taxon identifiers MUST NOT
be silently reassigned.

Historical records SHOULD retain their
original taxonomy version.

A later classification revision SHOULD
preserve the relationship to the original
classification where practical.

RTP v0.1 does not define automatic
taxonomy evolution or migration procedures.

---

## 36. Security and Governance

RTP records MAY contain descriptions
of sensitive reasoning activities.

Implementations SHOULD avoid unnecessary
collection of:

- Personal information
- Confidential documents
- Authentication credentials
- Private execution logs
- Restricted operational information

Classification records MUST NOT be
interpreted as authorization tokens.

A classification MUST NOT independently:

- Grant execution permissions
- Expand operational boundaries
- Allocate computational resources
- Override termination conditions
- Modify access control
- Authorize external transactions

Reasoning classification and operational
authority are separate concerns.

---

## 37. Interoperability

RTP is intended to remain independent
of specific AI vendors, models, and
execution environments.

Potential interoperability includes:

| Protocol | Potential Function |
|---|---|
| Concept Protocol | Shared conceptual definitions |
| Structural DNA | Structural descriptions |
| QuestionTube | Question lineage |
| RZIP | Reasoning structure preservation |
| Structural Asset Protocol | Reasoning asset registration |
| Reasoning Topology Lab | Reasoning relationship analysis |
| Reasoning Resource Governance | Resource regulation |
| Cognitive Switchboard | Reasoning function coordination |
| Reasoning Ecology Metrics | Quantitative observation |

These relationships are proposed
integration possibilities.

RTP v0.1 does not require these systems
as mandatory dependencies.

---

## 38. Conformance Levels

### 38.1 Record Conformance

A record is structurally conformant when
it satisfies the supported record format
and mandatory validation requirements.

### 38.2 Registry Conformance

A registry is conformant with RTP v0.1.0
when it contains the canonical five kingdoms
and fifteen taxa with valid identifiers,
relationships, and required definitions.

### 38.3 Validator Conformance

A reference validator is conformant when
it correctly accepts structurally valid records
and rejects records that violate mandatory
validation requirements.

### 38.4 Scientific Validation

Scientific validation is independent of
protocol conformance.

RTP conformance does not establish
scientific validity.

Future research SHOULD investigate:

- Inter-rater agreement
- Classification reproducibility
- Classification completeness
- Functional boundary reliability
- Measurement validity
- Human-AI comparison validity

---

## 39. Reference Implementation Scope

The reference implementation consists of:

```text
README.md
specs/taxonomy-v0.1.md
schemas/reasoning-taxon.schema.json
registry/taxa.json
examples/exploration.json
examples/boundary-control.json
examples/hybrid-reasoning.json
examples/unclassified.json
scripts/validate.py
.github/workflows/validate.yml
```

The validator SHOULD use the Python
standard library.

The JSON Schema defines the machine-readable
structural contract.

The Python reference validator checks the
supported structural and semantic constraints.

It is not required to implement a
general-purpose JSON Schema engine.

The implementation MUST NOT require
an external AI model or network service
for core record validation.

---

## 40. Known Limitations

RTP v0.1 has the following limitations:

- The taxonomy is experimentally defined.
- The classification boundaries are preliminary.
- The taxonomy is not exhaustive.
- Functional categories MAY overlap.
- Classification depends on observation granularity.
- Classification depends on evidence availability.
- Inter-rater reliability has not been established.
- Numerical classification methods remain undefined.
- Human and AI comparability remains unverified.
- Hidden reasoning processes are not observable through RTP.
- External provenance is not independently verified.
- Registry evolution procedures remain preliminary.

These limitations MUST NOT be concealed
when presenting RTP-based observations.

---

## 41. Design Invariants

The following invariants define the
architectural foundation of RTP.

```text
Classification is not execution.

Classification is not authority.

Classification is not intelligence ranking.

Classification is not proof of cognition.

Unclassified does not mean invalid.

Multiple membership does not mean inconsistency.

Preservation does not require continuous execution.

Observable evidence does not establish hidden processes.

Taxonomy is independent of measurement.

Measurement is independent of operational authority.
```

Future protocol development SHOULD
preserve these distinctions.

---

## 42. Conclusion

Reasoning Taxonomy Protocol establishes
an experimental foundation for describing
observable reasoning diversity.

Its purpose is not to construct a single
dominant form of intelligence.

Its purpose is to identify complementary
reasoning functions and provide a shared
vocabulary for observation, comparison,
preservation, and future research.

RTP defines the classification foundation.

Future measurement frameworks may quantify
observable reasoning characteristics.

Future dynamic frameworks may describe
their changes over time.

Future environmental frameworks may
coordinate their complementary functions.

---

## Specification Status

```text
Protocol: Reasoning Taxonomy Protocol
Abbreviation: RTP
Version: 0.1.0
Kingdoms: 5
Taxa: 15
Descriptive Axes: 7
Classification States: 3
Validation Rules: 26
Status: Experimental
```

---

> Classify observable reasoning.

> Preserve functional diversity.

> Preserve classification uncertainty.

> Separate description from authority.

> Understand reasoning before optimizing it.

---

End of Specification
