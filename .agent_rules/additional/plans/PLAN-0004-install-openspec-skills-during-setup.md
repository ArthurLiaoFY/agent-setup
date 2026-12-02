# PLAN-0004: Install OpenSpec Skills During Setup

## Overview

Keep implementation plans in the existing agent-setup workflow. Use OpenSpec only when a user asks to define or update a specification. Install OpenSpec workflows during agent setup, installing the official standalone CLI first when it is missing.

## Scope

Update CORE, the setup CLI, OpenSpec setup helpers, both READMEs, and focused tests.
For project installs, initialize OpenSpec in the target project and install project-scoped skills for the selected Agent profile.
For global Claude installs, install global skills without leaving an OpenSpec project scaffold under the global Claude directory.
If the CLI is missing, install the official standalone CLI in the user's local binary directory before writing agent-setup files. Do not require Node or edit shell startup files.

## Investigation

`agent-setup install` supports Claude, Codex, and GitHub Copilot profiles. Each command selects one profile.
The installer writes package-owned rules and invokes the OpenSpec CLI to install OpenSpec-owned skills.
The setup CLI supports a global Claude target at `~/.claude`.
The project has no runtime dependencies. Python's standard library includes subprocess and temporary-directory support.
The current environment has npm and npx, but it does not have the `openspec` command. OpenSpec's official standalone installer supports macOS/Linux and Windows, verifies release checksums, and installs to a user-local directory.
The official OpenSpec CLI supports `openspec init --tools <id> --scope project|global`. It installs the core workflows and creates an `openspec/` project structure for project setup.
The OpenSpec core workflow skills require the OpenSpec CLI.
PLAN-0001 documents installer ownership. PLAN-0003 documents task-start instruction loading. Neither plan requires changing the existing plan format.

## Proposed Approach

Keep Plan History and its numbered plan template unchanged. Add a CORE rule that invokes the installed OpenSpec proposal workflow only when the user asks to define or update a spec.
Map Claude to `claude`, Codex to `codex`, and Copilot to `github-copilot`.
Before writing agent-setup files, find the OpenSpec CLI. If missing, run the official standalone installer and validate the installed CLI. Do not require Node or edit shell startup files. On installation failure, write no agent-setup files.
For project installs, run `openspec init` against the selected target with project scope and the mapped tool id. Preserve tool ids recorded by an existing OpenSpec target marker when refreshing setup.
For global Claude installs, run `openspec init` with global scope against a temporary directory. Remove the temporary project scaffold after the command. Preserve tool ids recorded in the existing global OpenSpec target marker.
Run OpenSpec with standard input disabled. Do not pass a Copilot Cloud opt-in or opt-out flag.
Let OpenSpec own the generated skill files and OpenSpec project files. Keep them outside agent-setup's managed-file manifest.
Do not add an OpenSpec package dependency or replace an existing CLI installation.

## Implementation Steps

1. Add a focused OpenSpec setup module for CLI detection, official standalone installation, profile mapping, target preservation, and invocation.
2. Integrate OpenSpec setup into the `agent-setup install` command. Check prerequisites before agent-setup writes. Report OpenSpec command errors clearly.
3. Update CORE to keep Plan and Spec separate and route explicit spec requests to the OpenSpec proposal skill.
4. Update English and Chinese documentation with CLI auto-install behavior, profile behavior, and generated files.
5. Add tests for profile mapping, project setup, global setup cleanup, CLI auto-install, failure behavior, and CORE instructions.
6. Run focused tests and the complete test suite.
7. Inspect the final diff and verify no OpenSpec CLI or skill files were added to the Python package.

## Testing and Verification

Mock `subprocess.run` to verify the `openspec init` arguments for Claude, Codex, and Copilot project installs.
Verify project setup uses the target path, project scope, and the mapped tool id.
Verify global Claude setup uses global scope, writes skills through the OpenSpec CLI, and removes its temporary project scaffold.
Verify setup preserves tool ids in an existing OpenSpec target marker.
Verify setup does not change the user's Copilot Cloud choice.
Verify a missing OpenSpec CLI is installed from the official standalone installer before agent-setup modifies the target. Verify installer failure leaves the target untouched.
Verify CORE says plans remain unchanged and explicit spec-definition requests use the OpenSpec proposal skill.
Run `uv run pytest -q tests/test_cli.py tests/test_openspec_setup.py tests/test_package_resources.py`.
Run `uv run pytest -q`.
Run `git diff --check`.

## Risks and Open Questions

OpenSpec CLI versions or profile installation behavior may change. Use documented CLI arguments and report command output and failures.
OpenSpec creates files outside the agent-setup manifest. OpenSpec owns their updates and cleanup.
Project setup creates an OpenSpec scaffold as part of installing skills. The user selected the official `openspec init` workflow.
No open product decisions remain.

## Completion Criteria

CORE keeps Plan History unchanged and uses OpenSpec only for explicit spec-definition requests.
Project installation invokes OpenSpec with the selected profile and project scope.
Global Claude setup installs global OpenSpec skills and leaves no temporary `openspec/` directory.
Missing CLI behavior is clear and creates no agent-setup files.
OpenSpec-generated files remain outside the agent-setup manifest.
Focused tests, the full suite, and diff checks pass.

## Execution Summary

Added CORE guidance that keeps plans and specifications separate and uses the OpenSpec proposal skill for specification requests.
Added OpenSpec CLI checks and initialization for Claude, Codex, and GitHub Copilot setup. Project installs use project scope. Global Claude installs use global scope and remove the temporary OpenSpec scaffold.
Updated both READMEs. Added tests for profile mapping, scope, target preservation, CLI preflight, and CORE installation.
Added automatic installation of OpenSpec's official standalone CLI when it is missing. The installer downloads the platform script, leaves shell startup files unchanged, and verifies the CLI and required `init` options before setup modifies the target.
Updated both READMEs and added focused tests for installation success/failure. The focused suite passed with 65 tests. The full suite passed with 66 tests; its `uv build` subprocess required access to the local uv cache.
Ran `agent-setup install --codex /Users/wr80340/WorkSpace/agent_setup_test` successfully. It installed OpenSpec CLI 2.2.0 and generated seven Codex skills, `openspec/config.yaml`, and the project specs directory. Existing lesson and task files were preserved.
The first live run exposed a path-type issue when the newly installed CLI entered PATH; fixed it and reran successfully.
