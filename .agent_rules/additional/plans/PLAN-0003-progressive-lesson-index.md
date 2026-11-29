# PLAN-0003

## Overview

Require each supported agent profile to read shared instructions and a short lesson index at task start. Add CLI support to create lessons with index metadata and rebuild the index.

## Scope

Update shared rules, the three agent adapters, lesson resources, installation directories, the lesson CLI, and focused tests. Preserve existing lesson files and sequential identifiers.

## Investigation

CORE currently asks agents to read lessons only before repeating a workflow. Codex and Copilot adapters ask agents to read CORE only before implementation. Claude imports CORE directly.
The installer creates the lesson directory but does not install an index. The lesson command creates one detail file with Context, Lesson, Action, and Verification headings.
The project has two prior plans. Neither plan covers progressive lesson loading.

## Proposed Approach

Require CORE and the compact lesson index at the start of every task. Read full lesson files only when an index trigger matches the current task.
Standardize lesson trigger and prevention-rule fields. Add `lesson add NAME --trigger TEXT --rule TEXT` and `lesson sync [PATH]`. Generate the index from all numbered lesson files. Use title and path as a fallback for legacy files without metadata.

## Implementation Steps

1. Update CORE, adapter entry points, and the fundamental lesson instruction.
2. Add a packaged empty lesson index and install its directory.
3. Implement lesson metadata parsing, index generation, and CLI arguments.
4. Add tests for adapters, resources, lesson creation, synchronization, and validation errors.
5. Run the relevant tests and inspect the final diff.

## Testing and Verification

Run the CLI, installer, and package-resource test modules with pytest. Confirm all three adapters require task-start loading. Confirm `lesson add` writes valid metadata and updates the index. Confirm `lesson sync` indexes new and legacy lesson files. Confirm missing required arguments create no lesson file.

## Risks and Open Questions

Legacy lesson files may not contain trigger and prevention-rule fields. Keep those files unchanged and include their titles and paths in the generated index. No open product decisions remain.

## Completion Criteria

All three adapters require CORE and the lesson index at task start. New lessons use the standard format. The index can be rebuilt from existing files. Focused tests pass.

## Execution Summary

Implemented task-start loading rules for CORE and all three adapters. Added the packaged lesson index and standard lesson metadata. Added `lesson add` metadata options and `lesson sync`, with fallback entries for legacy files. Updated English and Chinese usage documentation.
The CLI, installer, and package-resource tests pass. The complete test suite passes. Recorded an observed CLI parsing lesson in the repository lesson directory.
