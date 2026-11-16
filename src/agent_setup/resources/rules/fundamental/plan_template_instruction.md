# Implementation Plan Template Instruction

## Purpose and Use

An implementation plan describes the work before implementation starts. Create a plan when CORE.md requires one, the user requests one, or the project workflow requires one.

Read the Plan History section in `.agent_rules/CORE.md` before creating a plan. Follow CORE.md for the required storage location. Follow existing project conventions for other plan details.

Store each plan under `.agent_rules/additional/plans/PLAN-XXXX.md`.

Run `agent-setup plan add "Short plan name"` from the project root when the command is available. The command creates the next plan file and adds the section headings. If the command is unavailable, create the file manually and use the naming and structure in this instruction.

- Inspect existing plan filenames.
- Create the next sequential plan number, such as `PLAN-0002.md`, after the highest existing `PLAN-XXXX` number.
- Use `PLAN-0001-my-task.md` only if a descriptive task suffix improves identification.
- If a filename uses a suffix, keep `PLAN-XXXX` as its required prefix.
- Follow the structure defined in this instruction file.
- Write the complete plan in ASD-STE100 controlled English.
- Use short, complete sentences.
- Use one instruction per sentence when practical.
- Use approved technical terms.
- Do not use vague words.
- Do not use ambiguous pronouns.
- Write steps in sequence.
- Use measurable completion conditions.
- Complete each section with project-specific information. Do not leave placeholder text in the plan.
- Write `Not applicable` and give a reason when a section does not apply.

## Section Guidance

Use this plan structure:

1. **Overview**: State the objective and the expected result. Keep this section brief.
2. **Scope**: Name the components and behavior covered by the work. State project boundaries that affect the work.
3. **Investigation**: Record verified facts, relevant files, current behavior, and constraints. Separate facts from assumptions.
4. **Proposed Approach**: Describe the selected design. Explain why it meets the objective.
5. **Implementation Steps**: List changes in execution order. Name the affected components. Describe the expected change for each step.
6. **Testing and Verification**: List checks that show whether each change works. Include commands or manual checks when known. State the expected results.
7. **Risks and Open Questions**: Record unresolved decisions and possible problems. State their impact. Add a mitigation when known.
8. **Completion Criteria**: List observable conditions that must be true before the work is complete.
9. **Execution Summary**: Leave this section empty until implementation ends. Then record actual changes, verification results, deviations from the plan, and remaining work.
