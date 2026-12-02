# PLAN-0005

## Overview
Make OpenSpec spec work check whether the project objective needs an update. Keep feature-level detail in OpenSpec artifacts. Update the objective only when confirmed project-level facts change.

## Scope
Update CORE and the task objective instruction. Add focused installer tests. Do not edit OpenSpec-generated skills or change OpenSpec artifact behavior.

## Investigation
CORE says to keep the task objective accurate when project purpose or scope changes. The fundamental task objective instruction limits updates to confirmed project facts. These rules do not require an explicit objective check during OpenSpec proposal work.
The generated `openspec-propose` skill creates planning artifacts and stops. OpenSpec owns this skill file, so agent-setup must set cross-skill behavior in its own rules.
The packaged `task_objective.md` is intentionally empty. Installer tests already verify CORE plan/spec guidance.
PLAN-0003 covers progressive task-start loading. PLAN-0004 covers installing OpenSpec. Neither plan defines objective synchronization during spec work.

## Proposed Approach
Add a CORE instruction for agents to review the current objective when proposing or updating a spec, then compare it with confirmed project-level facts before ending the OpenSpec proposal workflow.
Clarify the task objective instruction: update only confirmed changes to overall purpose, scope, constraints, or success criteria. Keep feature-specific requirements and acceptance criteria in OpenSpec. Ask the user if the project-level effect is unclear. Do not edit OpenSpec-owned skills.

## Implementation Steps
1. Update the CORE Task Objective and Specifications guidance.
2. Update the fundamental task objective instruction with the project-level update boundary.
3. Add installer tests that verify both rules are shipped.
4. Run focused tests, the full test suite, and `git diff --check`.

## Testing and Verification
Run `pytest -q tests/test_installer.py` and confirm the installed CORE and fundamental rule contain the new instructions.
Run the full test suite and confirm it passes.
Run `git diff --check` and confirm it reports no whitespace errors.

## Risks and Open Questions
An agent may mistake a feature-level proposal for a project-wide objective change. The rule will name project-level facts and explicitly keep feature requirements in OpenSpec. No open decisions remain.

## Completion Criteria
CORE requires an objective check during spec proposal or update work.
The fundamental instruction permits objective updates only for confirmed project-level changes and preserves user-managed content.
Tests and diff checks pass.

## Execution Summary
Updated CORE and the fundamental task objective instruction. OpenSpec proposal work now checks confirmed decisions against the project objective before completion. Objective updates are limited to project-wide changes; feature-specific requirements remain in OpenSpec. Added installer assertions for both instructions.
`pytest -q tests/test_installer.py` passed with 40 tests. The complete test suite passed with 66 tests. `git diff --check` passed.
No plan deviations remain.
