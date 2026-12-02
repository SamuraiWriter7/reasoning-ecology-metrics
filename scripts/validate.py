#!/usr/bin/env python3
"""Reference validator for Reasoning Taxonomy Protocol v0.1.0."""

from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path


# ============================================================
# 1. Configuration
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

VERSION = "0.1.0"

REGISTRY_PATH = ROOT / "registry" / "taxa.json"

SCHEMA_PATH = (
    ROOT / "schemas" / "reasoning-taxon.schema.json"
)

EXAMPLES_DIR = ROOT / "examples"

EXPECTED_EXAMPLES = (
    "exploration.json",
    "boundary-control.json",
    "hybrid-reasoning.json",
    "unclassified.json",
)

EXPECTED_KINGDOMS = {
    "EXP": "Exploria",
    "CON": "Constructia",
    "EVA": "Evaluata",
    "REG": "Regulata",
    "EVO": "Evolutia",
}

EXPECTED_TAXA = {
    "EXP-01": "Observation",
    "EXP-02": "Analogia",
    "EXP-03": "Divergence",
    "CON-01": "Modeling",
    "CON-02": "Integration",
    "CON-03": "Lineage",
    "EVA-01": "Comparison",
    "EVA-02": "Optimization",
    "EVA-03": "Risk",
    "REG-01": "Boundary",
    "REG-02": "Termination",
    "REG-03": "Priority",
    "EVO-01": "Learning",
    "EVO-02": "Mutation",
    "EVO-03": "Adaptation",
}

TAXON_PATTERN = re.compile(
    r"(EXP|CON|EVA|REG|EVO)-[0-9]{2}"
)

REQUIRED_FIELDS = {
    "reasoning_id",
    "taxonomy_version",
    "classification",
    "logic",
    "strategy",
    "life_form",
    "environment",
    "lineage",
    "state",
    "evidence",
}

CLASSIFICATION_FIELDS = {
    "status",
    "primary_taxon",
    "secondary_taxa",
    "candidate_taxa",
}

ENVIRONMENT_FIELDS = {
    "resource_budget",
    "human_governance",
}

EVIDENCE_FIELDS = {
    "type",
    "description",
}

CLASSIFICATION_STATES = {
    "classified",
    "ambiguous",
    "unclassified",
}

LOGIC_VALUES = {
    "deductive",
    "inductive",
    "abductive",
    "analogical",
}

STRATEGY_VALUES = {
    "sequential",
    "parallel",
    "iterative",
    "branching",
    "boundary_first",
}

LIFE_FORM_VALUES = {
    "ephemeral",
    "arboreal",
    "mycelial",
    "modular",
    "dormant",
}

RESOURCE_BUDGET_VALUES = {
    "bounded",
    "unbounded",
    "unknown",
}

HUMAN_GOVERNANCE_VALUES = {
    "required",
    "optional",
    "unknown",
}

OPERATIONAL_STATES = {
    "active",
    "dormant",
    "suspended",
    "terminated",
}

EVIDENCE_TYPES = {
    "observation",
    "output",
    "artifact",
    "execution_log",
    "validation",
    "state_transition",
}


# ============================================================
# 2. Validation Error
# ============================================================

class ValidationError(Exception):
    """Raised when an RTP validation rule is violated."""

    def __init__(self, rule: str, message: str):
        self.rule = rule
        self.message = message
        super().__init__(f"{rule}: {message}")


def require(
    condition: bool,
    rule: str,
    message: str,
) -> None:
    """Raise a validation error when a condition fails."""

    if not condition:
        raise ValidationError(rule, message)


# ============================================================
# 3. Utility Functions
# ============================================================

def is_non_empty_string(value) -> bool:
    return (
        isinstance(value, str)
        and bool(value.strip())
    )


def is_allowed(value, allowed: set) -> bool:
    return (
        isinstance(value, str)
        and value in allowed
    )


def reject_duplicate_keys(pairs):
    """Reject duplicate keys in JSON objects."""

    result = {}

    for key, value in pairs:
        require(
            key not in result,
            "RTP-V001",
            f"Duplicate JSON key: {key}",
        )
        result[key] = value

    return result


def reject_nonstandard_constant(value):
    """Reject NaN and Infinity JSON extensions."""

    raise ValidationError(
        "RTP-V001",
        f"Non-standard JSON constant: {value}",
    )


def load_json(path: Path):
    """Load a strict JSON document."""

    require(
        path.is_file(),
        "RTP-V001",
        f"File not found: {path}",
    )

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(
                file,
                object_pairs_hook=reject_duplicate_keys,
                parse_constant=reject_nonstandard_constant,
            )

    except (
        json.JSONDecodeError,
        UnicodeError,
        OSError,
        RecursionError,
    ) as exc:
        raise ValidationError(
            "RTP-V001",
            f"Unable to read JSON: {exc}",
        ) from exc


def validate_fields(
    obj,
    required_fields: set,
    location: str,
    rule: str,
    exact: bool = True,
) -> None:
    """Validate required and unsupported object fields."""

    require(
        isinstance(obj, dict),
        rule,
        f"{location} must be an object.",
    )

    fields = set(obj.keys())

    missing = required_fields - fields

    require(
        not missing,
        rule,
        f"{location} missing fields: {sorted(missing)}",
    )

    if exact:
        unexpected = fields - required_fields

        require(
            not unexpected,
            "RTP-V024",
            (
                f"{location} contains unsupported fields: "
                f"{sorted(unexpected)}"
            ),
        )


def validate_string_array(
    values,
    location: str,
    rule: str,
    duplicate_rule: str,
    allowed: set | None = None,
) -> None:
    """Validate an array of unique, non-empty strings."""

    require(
        isinstance(values, list),
        rule,
        f"{location} must be an array.",
    )

    for value in values:
        require(
            is_non_empty_string(value),
            rule,
            f"{location} contains an invalid string.",
        )

        if allowed is not None:
            require(
                value in allowed,
                rule,
                f"{location} contains unsupported value: {value}",
            )

    require(
        len(values) == len(set(values)),
        duplicate_rule,
        f"{location} contains duplicate values.",
    )


# ============================================================
# 4. Registry Validation
# ============================================================

def validate_registry(registry: dict) -> set[str]:
    """Validate the canonical RTP v0.1.0 registry."""

    validate_fields(
        registry,
        {"taxonomy_version", "kingdoms", "taxa"},
        "registry",
        "RTP-V021",
    )

    require(
        registry["taxonomy_version"] == VERSION,
        "RTP-V023",
        "Unsupported registry taxonomy version.",
    )

    kingdoms = registry["kingdoms"]
    taxa = registry["taxa"]

    require(
        isinstance(kingdoms, list),
        "RTP-V021",
        "Registry kingdoms must be an array.",
    )

    require(
        isinstance(taxa, list),
        "RTP-V021",
        "Registry taxa must be an array.",
    )

    kingdom_ids = set()
    taxon_ids = set()

    # --------------------------------------------------------
    # Kingdom validation
    # --------------------------------------------------------

    for kingdom in kingdoms:

        validate_fields(
            kingdom,
            {"kingdom_id", "name", "description"},
            "kingdom",
            "RTP-V021",
        )

        kingdom_id = kingdom["kingdom_id"]

        require(
            is_allowed(
                kingdom_id,
                set(EXPECTED_KINGDOMS),
            ),
            "RTP-V025",
            f"Unknown kingdom ID: {kingdom_id}",
        )

        require(
            kingdom_id not in kingdom_ids,
            "RTP-V021",
            f"Duplicate kingdom ID: {kingdom_id}",
        )

        require(
            kingdom["name"]
            == EXPECTED_KINGDOMS[kingdom_id],
            "RTP-V025",
            f"Incorrect kingdom name: {kingdom_id}",
        )

        require(
            is_non_empty_string(
                kingdom["description"]
            ),
            "RTP-V021",
            f"Missing kingdom description: {kingdom_id}",
        )

        kingdom_ids.add(kingdom_id)

    require(
        kingdom_ids == set(EXPECTED_KINGDOMS),
        "RTP-V025",
        "Registry must contain the canonical five kingdoms.",
    )

    # --------------------------------------------------------
    # Taxon validation
    # --------------------------------------------------------

    for taxon in taxa:

        validate_fields(
            taxon,
            {
                "taxon_id",
                "kingdom_id",
                "name",
                "definition",
                "indicators",
                "boundary",
            },
            "taxon",
            "RTP-V021",
        )

        taxon_id = taxon["taxon_id"]
        kingdom_id = taxon["kingdom_id"]

        require(
            isinstance(taxon_id, str)
            and TAXON_PATTERN.fullmatch(taxon_id)
            is not None,
            "RTP-V021",
            f"Invalid taxon ID: {taxon_id}",
        )

        require(
            taxon_id not in taxon_ids,
            "RTP-V021",
            f"Duplicate taxon ID: {taxon_id}",
        )

        require(
            taxon_id in EXPECTED_TAXA,
            "RTP-V025",
            f"Non-canonical taxon ID: {taxon_id}",
        )

        require(
            is_allowed(kingdom_id, kingdom_ids),
            "RTP-V022",
            f"Unknown parent kingdom: {kingdom_id}",
        )

        require(
            taxon_id.startswith(f"{kingdom_id}-"),
            "RTP-V022",
            f"Taxon prefix mismatch: {taxon_id}",
        )

        require(
            taxon["name"] == EXPECTED_TAXA[taxon_id],
            "RTP-V025",
            f"Incorrect canonical taxon name: {taxon_id}",
        )

        require(
            is_non_empty_string(taxon["definition"]),
            "RTP-V021",
            f"Missing taxon definition: {taxon_id}",
        )

        require(
            is_non_empty_string(taxon["boundary"]),
            "RTP-V021",
            f"Missing classification boundary: {taxon_id}",
        )

        indicators = taxon["indicators"]

        validate_string_array(
            indicators,
            f"{taxon_id}.indicators",
            "RTP-V021",
            "RTP-V021",
        )

        require(
            len(indicators) >= 1,
            "RTP-V021",
            f"No observable indicators: {taxon_id}",
        )

        taxon_ids.add(taxon_id)

    require(
        taxon_ids == set(EXPECTED_TAXA),
        "RTP-V025",
        "Registry must contain the canonical fifteen taxa.",
    )

    return taxon_ids


# ============================================================
# 5. Taxon Membership Validation
# ============================================================

def validate_taxon_id(
    taxon_id,
    registered_taxa: set[str],
    rule: str,
    location: str,
) -> None:

    require(
        isinstance(taxon_id, str),
        rule,
        f"{location} must contain a string taxon ID.",
    )

    require(
        TAXON_PATTERN.fullmatch(taxon_id) is not None,
        rule,
        f"Invalid taxon ID format: {taxon_id}",
    )

    require(
        taxon_id in registered_taxa,
        rule,
        f"Unregistered taxon ID: {taxon_id}",
    )


def validate_taxon_array(
    values,
    registered_taxa: set[str],
    location: str,
    rule: str,
    duplicate_rule: str,
) -> None:

    validate_string_array(
        values,
        location,
        rule,
        duplicate_rule,
    )

    for taxon_id in values:
        validate_taxon_id(
            taxon_id,
            registered_taxa,
            rule,
            location,
        )


# ============================================================
# 6. Classification Validation
# ============================================================

def validate_classification(
    classification: dict,
    registered_taxa: set[str],
    evidence: list,
) -> None:

    validate_fields(
        classification,
        CLASSIFICATION_FIELDS,
        "classification",
        "RTP-V005",
    )

    status = classification["status"]
    primary = classification["primary_taxon"]
    secondary = classification["secondary_taxa"]
    candidates = classification["candidate_taxa"]

    require(
        is_allowed(
            status,
            CLASSIFICATION_STATES,
        ),
        "RTP-V005",
        f"Unsupported classification status: {status}",
    )

    if primary is not None:
        validate_taxon_id(
            primary,
            registered_taxa,
            "RTP-V006",
            "primary_taxon",
        )

    validate_taxon_array(
        secondary,
        registered_taxa,
        "secondary_taxa",
        "RTP-V007",
        "RTP-V009",
    )

    validate_taxon_array(
        candidates,
        registered_taxa,
        "candidate_taxa",
        "RTP-V008",
        "RTP-V010",
    )

    require(
        primary not in secondary,
        "RTP-V011",
        "Primary taxon also appears as a secondary taxon.",
    )

    # --------------------------------------------------------
    # Classified
    # --------------------------------------------------------

    if status == "classified":

        require(
            primary is not None,
            "RTP-V012",
            "Classified records require a primary taxon.",
        )

        require(
            not candidates,
            "RTP-V012",
            "Classified records must not contain candidate taxa.",
        )

        require(
            len(evidence) >= 1,
            "RTP-V013",
            "Classified records require observable evidence.",
        )

    # --------------------------------------------------------
    # Ambiguous
    # --------------------------------------------------------

    elif status == "ambiguous":

        require(
            primary is None,
            "RTP-V012",
            "Ambiguous records must not assign a primary taxon.",
        )

        require(
            not secondary,
            "RTP-V012",
            "Ambiguous records must not assign secondary taxa.",
        )

        require(
            len(candidates) >= 2,
            "RTP-V012",
            "Ambiguous records require at least two candidate taxa.",
        )

        require(
            len(evidence) >= 1,
            "RTP-V013",
            "Ambiguous records require observable evidence.",
        )

    # --------------------------------------------------------
    # Unclassified
    # --------------------------------------------------------

    elif status == "unclassified":

        require(
            primary is None,
            "RTP-V012",
            "Unclassified records must not assign a primary taxon.",
        )

        require(
            not secondary,
            "RTP-V012",
            "Unclassified records must not assign secondary taxa.",
        )

        require(
            not candidates,
            "RTP-V012",
            "Unclassified records must not assign candidate taxa.",
        )


# ============================================================
# 7. Environment Validation
# ============================================================

def validate_environment(environment: dict) -> None:

    validate_fields(
        environment,
        ENVIRONMENT_FIELDS,
        "environment",
        "RTP-V017",
    )

    require(
        is_allowed(
            environment["resource_budget"],
            RESOURCE_BUDGET_VALUES,
        ),
        "RTP-V017",
        "Unsupported resource_budget value.",
    )

    require(
        is_allowed(
            environment["human_governance"],
            HUMAN_GOVERNANCE_VALUES,
        ),
        "RTP-V017",
        "Unsupported human_governance value.",
    )


# ============================================================
# 8. Evidence Validation
# ============================================================

def validate_evidence(evidence: list) -> None:

    require(
        isinstance(evidence, list),
        "RTP-V019",
        "Evidence must be an array.",
    )

    for index, entry in enumerate(evidence):

        location = f"evidence[{index}]"

        validate_fields(
            entry,
            EVIDENCE_FIELDS,
            location,
            "RTP-V019",
        )

        require(
            is_allowed(
                entry["type"],
                EVIDENCE_TYPES,
            ),
            "RTP-V019",
            f"{location} contains an unsupported evidence type.",
        )

        require(
            is_non_empty_string(
                entry["description"]
            ),
            "RTP-V019",
            f"{location} requires a non-empty description.",
        )


# ============================================================
# 9. Lineage Validation
# ============================================================

def validate_lineage(
    lineage: list,
    reasoning_id: str,
) -> None:

    validate_string_array(
        lineage,
        "lineage",
        "RTP-V020",
        "RTP-V020",
    )

    require(
        reasoning_id not in lineage,
        "RTP-V020",
        "Direct self-reference is prohibited.",
    )

    # External reference resolution and transitive
    # cycle detection are outside RTP v0.1 scope.


# ============================================================
# 10. Complete Record Validation
# ============================================================

def validate_record(
    record: dict,
    registered_taxa: set[str],
) -> None:
    """Validate an RTP v0.1.0 reasoning record."""

    require(
        isinstance(record, dict),
        "RTP-V001",
        "Reasoning record must be a JSON object.",
    )

    validate_fields(
        record,
        REQUIRED_FIELDS,
        "record",
        "RTP-V002",
    )

    require(
        is_non_empty_string(record["reasoning_id"]),
        "RTP-V003",
        "reasoning_id must be a non-empty string.",
    )

    require(
        record["taxonomy_version"] == VERSION,
        "RTP-V004",
        "Unsupported record taxonomy version.",
    )

    # Evidence is structurally validated before
    # classification-dependent requirements.

    validate_evidence(record["evidence"])

    validate_classification(
        record["classification"],
        registered_taxa,
        record["evidence"],
    )

    validate_string_array(
        record["logic"],
        "logic",
        "RTP-V014",
        "RTP-V026",
        LOGIC_VALUES,
    )

    validate_string_array(
        record["strategy"],
        "strategy",
        "RTP-V015",
        "RTP-V026",
        STRATEGY_VALUES,
    )

    validate_string_array(
        record["life_form"],
        "life_form",
        "RTP-V016",
        "RTP-V026",
        LIFE_FORM_VALUES,
    )

    validate_environment(
        record["environment"]
    )

    require(
        is_allowed(
            record["state"],
            OPERATIONAL_STATES,
        ),
        "RTP-V018",
        "Unsupported operational state.",
    )

    validate_lineage(
        record["lineage"],
        record["reasoning_id"],
    )


# ============================================================
# 11. Schema Document Check
# ============================================================

def validate_schema_document() -> None:
    """Perform a lightweight schema document check."""

    schema = load_json(SCHEMA_PATH)

    require(
        isinstance(schema, dict),
        "RTP-V001",
        "Schema document must be a JSON object.",
    )

    require(
        schema.get("$schema")
        == "https://json-schema.org/draft/2020-12/schema",
        "RTP-V001",
        "Unexpected JSON Schema dialect.",
    )

    require(
        schema.get("type") == "object",
        "RTP-V001",
        "Schema root type must be object.",
    )

    require(
        schema.get("additionalProperties") is False,
        "RTP-V001",
        "Schema must reject unsupported top-level fields.",
    )

    required = schema.get("required")

    validate_string_array(
        required,
        "schema.required",
        "RTP-V002",
        "RTP-V002",
    )

    require(
        set(required) == REQUIRED_FIELDS,
        "RTP-V002",
        "Schema required fields differ from validator.",
    )

    properties = schema.get("properties")

    require(
        isinstance(properties, dict)
        and set(properties) == REQUIRED_FIELDS,
        "RTP-V002",
        "Schema properties differ from validator.",
    )

    version_rule = properties["taxonomy_version"]

    require(
        isinstance(version_rule, dict)
        and version_rule.get("const") == VERSION,
        "RTP-V004",
        "Schema taxonomy version differs from validator.",
    )


# ============================================================
# 12. Internal Test Records
# ============================================================

def make_classified_record() -> dict:

    return {
        "reasoning_id": "RT-TEST-001",
        "taxonomy_version": VERSION,
        "classification": {
            "status": "classified",
            "primary_taxon": "REG-01",
            "secondary_taxa": ["CON-01"],
            "candidate_taxa": [],
        },
        "logic": ["deductive"],
        "strategy": ["boundary_first"],
        "life_form": ["modular"],
        "environment": {
            "resource_budget": "bounded",
            "human_governance": "required",
        },
        "lineage": [],
        "state": "terminated",
        "evidence": [
            {
                "type": "output",
                "description": (
                    "Defined a permitted exploration boundary."
                ),
            }
        ],
    }


def make_ambiguous_record() -> dict:

    record = make_classified_record()

    record["reasoning_id"] = "RT-TEST-002"

    record["classification"] = {
        "status": "ambiguous",
        "primary_taxon": None,
        "secondary_taxa": [],
        "candidate_taxa": [
            "EXP-02",
            "CON-02",
        ],
    }

    record["evidence"] = [
        {
            "type": "observation",
            "description": (
                "The principal function could not be "
                "distinguished between analogy and integration."
            ),
        }
    ]

    return record


def make_unclassified_record() -> dict:

    record = make_classified_record()

    record["reasoning_id"] = "RT-TEST-003"

    record["classification"] = {
        "status": "unclassified",
        "primary_taxon": None,
        "secondary_taxa": [],
        "candidate_taxa": [],
    }

    record["logic"] = []
    record["strategy"] = []
    record["life_form"] = []
    record["lineage"] = []
    record["evidence"] = []

    record["environment"] = {
        "resource_budget": "unknown",
        "human_governance": "unknown",
    }

    return record


# ============================================================
# 13. Internal Test Helpers
# ============================================================

def expect_pass(
    name: str,
    operation,
) -> None:

    try:
        operation()

    except ValidationError as exc:
        raise ValidationError(
            "SELF-TEST",
            f"{name}: unexpected rejection: {exc}",
        ) from exc

    print(f"[PASS] self-test: {name}")


def expect_fail(
    name: str,
    operation,
    expected_rule: str,
) -> None:

    try:
        operation()

    except ValidationError as exc:

        require(
            exc.rule == expected_rule,
            "SELF-TEST",
            (
                f"{name}: expected {expected_rule}, "
                f"received {exc.rule}: {exc.message}"
            ),
        )

        print(
            f"[PASS] self-test: {name} "
            f"(rejected: {exc.rule})"
        )

        return

    raise ValidationError(
        "SELF-TEST",
        f"{name}: invalid input was accepted.",
    )


def set_field(
    record: dict,
    path: tuple,
    value,
) -> None:
    """Modify a nested field for negative testing."""

    target = record

    for key in path[:-1]:
        target = target[key]

    target[path[-1]] = value


# ============================================================
# 14. Record Self-Tests
# ============================================================

def run_record_self_tests(
    registered_taxa: set[str],
) -> int:

    classified = make_classified_record()
    ambiguous = make_ambiguous_record()
    unclassified = make_unclassified_record()

    passed = 0

    # --------------------------------------------------------
    # Positive tests
    # --------------------------------------------------------

    positive_tests = [
        ("valid classified record", classified),
        ("valid ambiguous record", ambiguous),
        ("valid unclassified record", unclassified),
    ]

    for name, record in positive_tests:

        expect_pass(
            name,
            lambda r=record: validate_record(
                r,
                registered_taxa,
            ),
        )

        passed += 1

    # --------------------------------------------------------
    # Negative tests
    # --------------------------------------------------------

    negative_tests = [
        (
            "empty reasoning ID",
            classified,
            ("reasoning_id",),
            "   ",
            "RTP-V003",
        ),
        (
            "unsupported taxonomy version",
            classified,
            ("taxonomy_version",),
            "9.9.9",
            "RTP-V004",
        ),
        (
            "invalid classification status",
            classified,
            ("classification", "status"),
            "invalid",
            "RTP-V005",
        ),
        (
            "unregistered primary taxon",
            classified,
            ("classification", "primary_taxon"),
            "REG-99",
            "RTP-V006",
        ),
        (
            "unregistered secondary taxon",
            classified,
            ("classification", "secondary_taxa"),
            ["CON-99"],
            "RTP-V007",
        ),
        (
            "unregistered candidate taxon",
            ambiguous,
            ("classification", "candidate_taxa"),
            ["EXP-02", "CON-99"],
            "RTP-V008",
        ),
        (
            "duplicate secondary taxa",
            classified,
            ("classification", "secondary_taxa"),
            ["CON-01", "CON-01"],
            "RTP-V009",
        ),
        (
            "duplicate candidate taxa",
            ambiguous,
            ("classification", "candidate_taxa"),
            ["EXP-02", "EXP-02"],
            "RTP-V010",
        ),
        (
            "primary-secondary overlap",
            classified,
            ("classification", "secondary_taxa"),
            ["REG-01"],
            "RTP-V011",
        ),
        (
            "classified without primary taxon",
            classified,
            ("classification", "primary_taxon"),
            None,
            "RTP-V012",
        ),
        (
            "classified with candidate taxa",
            classified,
            ("classification", "candidate_taxa"),
            ["EXP-01"],
            "RTP-V012",
        ),
        (
            "classified without evidence",
            classified,
            ("evidence",),
            [],
            "RTP-V013",
        ),
        (
            "ambiguous with primary taxon",
            ambiguous,
            ("classification", "primary_taxon"),
            "EXP-02",
            "RTP-V012",
        ),
        (
            "ambiguous with secondary taxa",
            ambiguous,
            ("classification", "secondary_taxa"),
            ["CON-01"],
            "RTP-V012",
        ),
        (
            "ambiguous with one candidate",
            ambiguous,
            ("classification", "candidate_taxa"),
            ["EXP-02"],
            "RTP-V012",
        ),
        (
            "ambiguous without evidence",
            ambiguous,
            ("evidence",),
            [],
            "RTP-V013",
        ),
        (
            "unclassified with primary taxon",
            unclassified,
            ("classification", "primary_taxon"),
            "REG-01",
            "RTP-V012",
        ),
        (
            "unclassified with secondary taxa",
            unclassified,
            ("classification", "secondary_taxa"),
            ["CON-01"],
            "RTP-V012",
        ),
        (
            "unclassified with candidate taxa",
            unclassified,
            ("classification", "candidate_taxa"),
            ["EXP-01"],
            "RTP-V012",
        ),
        (
            "unsupported logical method",
            classified,
            ("logic",),
            ["unsupported"],
            "RTP-V014",
        ),
        (
            "unsupported reasoning strategy",
            classified,
            ("strategy",),
            ["unsupported"],
            "RTP-V015",
        ),
        (
            "unsupported life form",
            classified,
            ("life_form",),
            ["unsupported"],
            "RTP-V016",
        ),
        (
            "invalid resource budget",
            classified,
            ("environment", "resource_budget"),
            "unlimited",
            "RTP-V017",
        ),
        (
            "invalid human governance",
            classified,
            ("environment", "human_governance"),
            "invalid",
            "RTP-V017",
        ),
        (
            "unsupported operational state",
            classified,
            ("state",),
            "running_forever",
            "RTP-V018",
        ),
        (
            "invalid evidence type",
            classified,
            ("evidence", 0, "type"),
            "hidden_reasoning",
            "RTP-V019",
        ),
        (
            "empty evidence description",
            classified,
            ("evidence", 0, "description"),
            "   ",
            "RTP-V019",
        ),
        (
            "lineage self-reference",
            classified,
            ("lineage",),
            [classified["reasoning_id"]],
            "RTP-V020",
        ),
        (
            "duplicate lineage reference",
            classified,
            ("lineage",),
            ["RT-000", "RT-000"],
            "RTP-V020",
        ),
        (
            "empty lineage reference",
            classified,
            ("lineage",),
            [""],
            "RTP-V020",
        ),
        (
            "duplicate logical method",
            classified,
            ("logic",),
            ["deductive", "deductive"],
            "RTP-V026",
        ),
        (
            "duplicate strategy",
            classified,
            ("strategy",),
            ["boundary_first", "boundary_first"],
            "RTP-V026",
        ),
        (
            "duplicate life form",
            classified,
            ("life_form",),
            ["modular", "modular"],
            "RTP-V026",
        ),
        (
            "non-string logical method",
            classified,
            ("logic",),
            [{}],
            "RTP-V014",
        ),
        (
            "invalid classification object",
            classified,
            ("classification",),
            [],
            "RTP-V005",
        ),
        (
            "invalid evidence array",
            classified,
            ("evidence",),
            {},
            "RTP-V019",
        ),
        (
            "unsupported top-level field",
            classified,
            ("reasoning_score",),
            0.95,
            "RTP-V024",
        ),
        (
            "unsupported classification field",
            classified,
            ("classification", "confidence"),
            0.95,
            "RTP-V024",
        ),
    ]

    for (
        name,
        source,
        path,
        value,
        rule,
    ) in negative_tests:

        record = copy.deepcopy(source)

        set_field(
            record,
            path,
            value,
        )

        expect_fail(
            name,
            lambda r=record: validate_record(
                r,
                registered_taxa,
            ),
            rule,
        )

        passed += 1

    # Missing required field

    missing = copy.deepcopy(classified)

    del missing["reasoning_id"]

    expect_fail(
        "missing required field",
        lambda: validate_record(
            missing,
            registered_taxa,
        ),
        "RTP-V002",
    )

    passed += 1

    # Non-object record

    expect_fail(
        "non-object reasoning record",
        lambda: validate_record(
            [],
            registered_taxa,
        ),
        "RTP-V001",
    )

    passed += 1

    return passed


# ============================================================
# 15. Registry Self-Tests
# ============================================================

def run_registry_self_tests(
    registry: dict,
) -> int:

    passed = 0

    tests = []

    duplicate_kingdom = copy.deepcopy(registry)

    duplicate_kingdom["kingdoms"].append(
        copy.deepcopy(
            duplicate_kingdom["kingdoms"][0]
        )
    )

    tests.append(
        (
            "duplicate kingdom ID",
            duplicate_kingdom,
            "RTP-V021",
        )
    )

    duplicate_taxon = copy.deepcopy(registry)

    duplicate_taxon["taxa"].append(
        copy.deepcopy(
            duplicate_taxon["taxa"][0]
        )
    )

    tests.append(
        (
            "duplicate taxon ID",
            duplicate_taxon,
            "RTP-V021",
        )
    )

    unknown_kingdom = copy.deepcopy(registry)

    unknown_kingdom["taxa"][0]["kingdom_id"] = "UNK"

    tests.append(
        (
            "unknown parent kingdom",
            unknown_kingdom,
            "RTP-V022",
        )
    )

    wrong_prefix = copy.deepcopy(registry)

    original_kingdom = (
        wrong_prefix["taxa"][0]["kingdom_id"]
    )

    wrong_prefix["taxa"][0]["kingdom_id"] = next(
        kingdom_id
        for kingdom_id in EXPECTED_KINGDOMS
        if kingdom_id != original_kingdom
    )

    tests.append(
        (
            "taxon prefix mismatch",
            wrong_prefix,
            "RTP-V022",
        )
    )

    wrong_version = copy.deepcopy(registry)

    wrong_version["taxonomy_version"] = "9.9.9"

    tests.append(
        (
            "unsupported registry version",
            wrong_version,
            "RTP-V023",
        )
    )

    missing_taxon = copy.deepcopy(registry)

    missing_taxon["taxa"].pop()

    tests.append(
        (
            "missing canonical taxon",
            missing_taxon,
            "RTP-V025",
        )
    )

    missing_kingdom = copy.deepcopy(registry)

    missing_kingdom["kingdoms"].pop()

    tests.append(
        (
            "missing canonical kingdom",
            missing_kingdom,
            "RTP-V025",
        )
    )

    wrong_name = copy.deepcopy(registry)

    wrong_name["taxa"][0]["name"] = "RenamedTaxon"

    tests.append(
        (
            "incorrect canonical taxon name",
            wrong_name,
            "RTP-V025",
        )
    )

    empty_definition = copy.deepcopy(registry)

    empty_definition["taxa"][0]["definition"] = ""

    tests.append(
        (
            "empty taxon definition",
            empty_definition,
            "RTP-V021",
        )
    )

    empty_boundary = copy.deepcopy(registry)

    empty_boundary["taxa"][0]["boundary"] = "   "

    tests.append(
        (
            "empty classification boundary",
            empty_boundary,
            "RTP-V021",
        )
    )

    empty_indicators = copy.deepcopy(registry)

    empty_indicators["taxa"][0]["indicators"] = []

    tests.append(
        (
            "missing observable indicators",
            empty_indicators,
            "RTP-V021",
        )
    )

    for name, data, rule in tests:

        expect_fail(
            name,
            lambda r=data: validate_registry(r),
            rule,
        )

        passed += 1

    return passed


# ============================================================
# 16. Example Validation
# ============================================================

def validate_examples(
    registered_taxa: set[str],
) -> tuple[int, int]:

    passed = 0
    failed = 0

    paths = sorted(
        EXAMPLES_DIR.glob("*.json")
    )

    available = {
        path.name
        for path in paths
    }

    for filename in EXPECTED_EXAMPLES:

        if filename not in available:

            print(
                f"[FAIL] examples/{filename}: "
                "Required example not found."
            )

            failed += 1

    for path in paths:

        relative = path.relative_to(ROOT)

        try:

            record = load_json(path)

            validate_record(
                record,
                registered_taxa,
            )

            print(f"[PASS] {relative.as_posix()}")

            passed += 1

        except ValidationError as exc:

            print(
                f"[FAIL] {relative.as_posix()}: {exc}"
            )

            failed += 1

    return passed, failed


# ============================================================
# 17. Main Entry Point
# ============================================================

def main() -> int:

    print("=" * 60)
    print("Reasoning Taxonomy Protocol Validator")
    print(f"Version: {VERSION}")
    print("=" * 60)

    # --------------------------------------------------------
    # Registry
    # --------------------------------------------------------

    try:

        registry = load_json(REGISTRY_PATH)

        registered_taxa = validate_registry(
            registry
        )

        print("[PASS] registry/taxa.json")

        print(
            "       "
            f"Kingdoms: {len(registry['kingdoms'])}"
        )

        print(
            "       "
            f"Taxa: {len(registered_taxa)}"
        )

    except ValidationError as exc:

        print(f"[FAIL] registry/taxa.json: {exc}")

        return 1

    # --------------------------------------------------------
    # Schema
    # --------------------------------------------------------

    try:

        validate_schema_document()

        print(
            "[PASS] schemas/reasoning-taxon.schema.json "
            "(basic document check)"
        )

    except ValidationError as exc:

        print(
            "[FAIL] schemas/reasoning-taxon.schema.json: "
            f"{exc}"
        )

        return 1

    # --------------------------------------------------------
    # Examples
    # --------------------------------------------------------

    print()
    print("Validating example records")
    print("-" * 60)

    passed, failed = validate_examples(
        registered_taxa
    )

    # --------------------------------------------------------
    # Internal tests
    # --------------------------------------------------------

    print()
    print("Running internal self-tests")
    print("-" * 60)

    try:

        record_tests = run_record_self_tests(
            registered_taxa
        )

        registry_tests = run_registry_self_tests(
            registry
        )

    except ValidationError as exc:

        print(f"[FAIL] {exc}")

        return 1

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    print()
    print("=" * 60)
    print("Validation Summary")
    print("=" * 60)

    print(
        f"Kingdoms          : "
        f"{len(registry['kingdoms'])}"
    )

    print(
        f"Taxa              : "
        f"{len(registered_taxa)}"
    )

    print(f"Examples passed   : {passed}")
    print(f"Examples failed   : {failed}")
    print(f"Record self-tests : {record_tests}")
    print(f"Registry tests    : {registry_tests}")

    print(
        f"Total self-tests  : "
        f"{record_tests + registry_tests}"
    )

    print("-" * 60)

    if failed > 0:

        print("RESULT: FAIL")

        return 1

    print("RESULT: PASS")

    print()
    print(
        "Validation establishes structural consistency."
    )

    print(
        "It does not establish scientific validity "
        "or evidence authenticity."
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
