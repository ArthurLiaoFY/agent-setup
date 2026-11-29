# Lesson Learned Instruction

Lesson records are project-specific. Store each lesson under
`.agent_rules/additional/lesson_learned/LESSON-XXXX.md`.

- At the start of every task, read `.agent_rules/additional/lesson_learned/INDEX.md`.
- Read a full lesson file only when its trigger matches the current task. Read it before taking
  action on that part of the task.
- Create the next lesson number from the highest existing `LESSON-XXXX` number.
- Use the format `LESSON-0001.md`, `LESSON-0002.md`, and subsequent sequential numbers.
- Record a lesson only when observable experience identifies a mistake, correction, or prevention rule.
- Include `## Trigger` and `## Prevention Rule` sections near the start of every lesson. Keep each
  section to a short bullet that can be copied into the index.
- Include `## Context`, `## Lesson`, `## Action`, and `## Verification` sections for the full record.
- Use short bullet points in lesson sections.
- Keep the index concise. List each lesson with its trigger and prevention rule. Use the title and
  file path when an older lesson has no trigger or prevention-rule metadata.
- Do not edit `INDEX.md` by hand. Run `agent-setup lesson sync` after adding or editing lesson files.
- Do not overwrite existing lesson files.
