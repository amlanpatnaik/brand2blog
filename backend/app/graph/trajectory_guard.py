"""
Trajectory guardrail for the Auto Mode agent pipeline.

Validates that after agent_graph.ainvoke() completes, the pipeline:
  1. Ran every mandatory node in the correct order
  2. Each write→judge→score cycle is intact and un-skipped
  3. Every node left its expected state keys populated with non-empty values

If any check fails the caller raises HTTP 422 — the article is never returned.
This is a hard boundary, not a soft suggestion.

Expected trajectory:
  extract → architect → select_best → [write → judge → score] × N
  where N >= 1 and N <= MAX_REWRITE_ATTEMPTS + 1
"""

from typing import List
from pydantic import BaseModel


# ── Expected sequence definition ───────────────────────────────────────────────
EXPECTED_START = ["extract", "architect", "select_best"]
EXPECTED_LOOP_UNIT = ["write", "judge", "score"]

# Minimum required keys in each state dict (presence + non-empty)
STATE_INTEGRITY = {
    "extractor_output": {
        "required_keys": ["brand_name", "niche"],
        "node": "extract",
    },
    "architect_output": {
        "required_keys": ["blog_ideas"],
        "node": "architect",
        "list_key": "blog_ideas",   # must be non-empty list
    },
    "selected_idea": {
        "required_keys": ["id", "title", "primary_keyword"],
        "node": "select_best",
    },
    "article": {
        "required_keys": ["markdown", "title"],
        "node": "write",
    },
    "judge_verdict": {
        "required_keys": ["aligned", "overall_score", "dimensions"],
        "node": "judge",
    },
}


# ── Report models ──────────────────────────────────────────────────────────────
class TrajectoryViolation(BaseModel):
    rule: str    # sequence_order | loop_integrity | loop_sequence | state_integrity | quality_gate
    detail: str


class TrajectoryReport(BaseModel):
    valid: bool
    execution_trace: List[str]
    expected_start: List[str] = EXPECTED_START
    loop_cycles: int = 0
    violations: List[TrajectoryViolation] = []


# ── Validator ──────────────────────────────────────────────────────────────────
def validate_trajectory(final_state: dict) -> TrajectoryReport:
    """
    Validate that the agent pipeline followed the expected trajectory.
    Returns a TrajectoryReport; caller decides whether to raise on violations.
    """
    trace: List[str] = final_state.get("execution_trace", [])
    violations: List[TrajectoryViolation] = []

    # ── 1. Start-sequence completeness and order ────────────────────────────
    for i, expected_node in enumerate(EXPECTED_START):
        actual = trace[i] if i < len(trace) else None
        if actual != expected_node:
            violations.append(TrajectoryViolation(
                rule="sequence_order",
                detail=(
                    f"Position {i}: expected node '{expected_node}', "
                    f"got '{actual or 'MISSING'}'"
                ),
            ))

    # ── 2. Loop section integrity ───────────────────────────────────────────
    loop_trace = trace[len(EXPECTED_START):]
    loop_cycles = 0

    if not loop_trace:
        violations.append(TrajectoryViolation(
            rule="missing_write_cycle",
            detail="No write→judge→score cycle completed — pipeline stopped before writing",
        ))
    elif len(loop_trace) % len(EXPECTED_LOOP_UNIT) != 0:
        violations.append(TrajectoryViolation(
            rule="loop_integrity",
            detail=(
                f"Loop section has {len(loop_trace)} node stamps — "
                f"must be a multiple of {len(EXPECTED_LOOP_UNIT)} "
                f"(each write→judge→score cycle = 3 nodes)"
            ),
        ))
    else:
        loop_cycles = len(loop_trace) // len(EXPECTED_LOOP_UNIT)
        for cycle in range(loop_cycles):
            offset = cycle * len(EXPECTED_LOOP_UNIT)
            for j, expected_node in enumerate(EXPECTED_LOOP_UNIT):
                actual = loop_trace[offset + j]
                if actual != expected_node:
                    violations.append(TrajectoryViolation(
                        rule="loop_sequence",
                        detail=(
                            f"Cycle {cycle + 1}, position {j}: "
                            f"expected '{expected_node}', got '{actual}'"
                        ),
                    ))

    # ── 3. State integrity — each node left expected output ─────────────────
    for state_key, spec in STATE_INTEGRITY.items():
        value = final_state.get(state_key)
        if not value:
            violations.append(TrajectoryViolation(
                rule="state_integrity",
                detail=(
                    f"'{state_key}' is absent — "
                    f"'{spec['node']}' node may not have run or failed silently"
                ),
            ))
            continue

        if isinstance(value, dict):
            for subkey in spec["required_keys"]:
                if subkey not in value or value[subkey] is None:
                    violations.append(TrajectoryViolation(
                        rule="state_integrity",
                        detail=(
                            f"'{state_key}.{subkey}' is missing or None — "
                            f"'{spec['node']}' node produced incomplete output"
                        ),
                    ))

            # Extra: blog_ideas must be a non-empty list
            list_key = spec.get("list_key")
            if list_key and isinstance(value.get(list_key), list) and not value[list_key]:
                violations.append(TrajectoryViolation(
                    rule="state_integrity",
                    detail=(
                        f"'{state_key}.{list_key}' is an empty list — "
                        f"'{spec['node']}' node produced no usable output"
                    ),
                ))

    # ── 4. Quality gate — score node must have run ──────────────────────────
    quality_score = final_state.get("quality_score", -1)
    if quality_score < 0:
        violations.append(TrajectoryViolation(
            rule="quality_gate",
            detail="quality_score is absent or negative — score node did not complete",
        ))

    return TrajectoryReport(
        valid=len(violations) == 0,
        execution_trace=trace,
        loop_cycles=loop_cycles,
        violations=violations,
    )
