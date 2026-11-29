# Lesson Learned Index

Read this index at the start of every task. Read a linked lesson in full only when its trigger
matches the current task.

| Lesson | Trigger | Prevention rule |
| --- | --- | --- |
| [LESSON-0001: Argparse optional target paths](LESSON-0001-argparse-optional-target-paths.md) | When a CLI command accepts an optional positional path after named options | Test the documented argument order because argparse may reject trailing positionals after options. |
