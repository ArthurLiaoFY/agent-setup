# Agent Instructions

## Scope

Follow these instructions for every task performed in this workspace.

## Start Every Task

At the start of every task, read this file and `.agent_rules/additional/lesson_learned/INDEX.md`.
Use the index to identify lessons that match the task. Read each matching lesson before taking
action. Do not wait until implementation starts to load these instructions.

## Code Implementation

When the user asks to implement, modify, add, refactor, or generate code, consult the project structure guidelines before changing files:

- Project-level rules: `.agent_rules/fundamental/project_structure/project-level.md`
- Submodule-level rules: `.agent_rules/fundamental/project_structure/submodule-level.md`

Read the applicable guideline(s), then apply them to the generated code.

### Required Behavior

1. If the task affects the project root, entry point, top-level configuration, `src/`, or project-level tests, follow `project-level.md`.
2. If the task creates or modifies code inside a submodule, follow both `project-level.md` and `submodule-level.md`.
3. Preserve existing public APIs, file responsibilities, module boundaries, and project conventions.
4. Do not create files or directories that conflict with the documented project structure.
5. Add or update tests according to the project-level and submodule-level requirements.
6. Report the files changed and verify the smallest relevant test suite.

## Pre-Implementation Check

Before changing project files for an implementation task, complete these checks and report the results to the user in a short progress update:

- **Rules read:** List the applicable instruction files that you read. Include the project-structure rules and any task-specific fundamental instruction.
- **Existing plans:** State which relevant plans you reviewed, or state that no relevant plan exists.
- **Plan:** If Plan History requires a plan, create it from the complete template and save it under `.agent_rules/additional/plans/`. Report its path. If no plan is required, state that and confirm that you checked every Plan History condition.
- **Change scope:** Summarize the files or components that you expect to change.

Do not start implementation until all applicable rules have been read and every required plan has been completed and saved.

## General Rules

- Inspect the existing implementation before modifying it.
- Keep changes focused and avoid unrelated cleanup.
- Do not overwrite existing configuration or dependency declarations without authorization.
- Ask for clarification when requirements affect project structure and no existing convention resolves the decision.
- For non-code tasks, use the most relevant workspace documentation instead of applying implementation rules automatically.

## Task Objective

- Read `.agent_rules/additional/task_objective.md` when the project objective is needed to make a task decision.
- Before reading or updating the task objective, read `.agent_rules/fundamental/task_objective_instruction.md`.
- Keep `.agent_rules/additional/task_objective.md` accurate when implementation changes affect the project's purpose or scope.
- When the task objective is updated, explain the update briefly to the user.
- `.agent_rules/additional/task_objective.md` starts empty and should be updated progressively as facts are established.
- Do not modify the task objective based on assumptions or unverified interpretations.
- Update it only when the project scope or objective is explicitly established or validated.

## Plan History

- Treat work as complex when one or more of these conditions apply. Create and save an implementation plan before making changes:
  - The task is expected to add, modify, or delete more than five files.
  - The task includes a refactor that changes the structure or responsibilities of existing code.
  - Plan mode is active.
  - The user requests a plan.
  - The project workflow requires a plan.
- For these plans, read `.agent_rules/fundamental/plan_template_instruction.md` and use its complete template.
- Save each plan under `.agent_rules/additional/plans/` and follow the template instruction for its filename and numbering.
- When an existing plan is relevant, review it for prior decisions and conflicts.
- Resolve conflicts according to the project's established process. Ask the user only when that process does not resolve the conflict.

## Specifications

- Keep specifications separate from implementation plans. Plans record the scope and steps for a unit of implementation work. Specifications record the system's expected behavior and requirements.
- When the user asks to define or update a specification, use the installed OpenSpec proposal skill and follow the OpenSpec project schema. Use the active assistant's skill invocation syntax. For Codex, invoke `$openspec-propose`.
- Review existing OpenSpec specifications and active changes before defining a specification. Let OpenSpec create and manage its specification artifacts.
- Before completing OpenSpec proposal work, compare its confirmed decisions with `.agent_rules/additional/task_objective.md`. Update the objective if the work establishes or changes the project's overall purpose, scope, constraints, or success criteria. Keep feature-specific requirements and acceptance criteria in OpenSpec.
- If it is unclear whether a proposed change affects the project-level objective, ask the user before changing the objective.
- A specification request does not replace Plan History. Create a numbered implementation plan only when a Plan History condition independently requires one.
- If the OpenSpec skill or CLI is unavailable, tell the user that OpenSpec setup is required. Do not turn the specification request into a numbered implementation plan.

## Lesson Learned

- Review `.agent_rules/fundamental/lesson_learned_instruction.md` before recording a lesson.
- Review lesson files in `.agent_rules/additional/lesson_learned/` before repeating a workflow.
- Record each new lesson in `.agent_rules/additional/lesson_learned/LESSON-XXXX.md`.
- Assign the next lesson number after the highest existing `LESSON-XXXX.md` file.
- Record lessons as bullet points only, describing the mistake, the correct approach, and the future prevention rule.
- Add a lesson only when it resulted from observable experience rather than speculation.
- Keep this file concise and update it when the execution approach materially improves.
