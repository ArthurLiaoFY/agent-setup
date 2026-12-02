src/agent_setup/resources/
├── core/
│   └── CORE.md
├── adapters/
│   ├── claude/
│   │   └── CLAUDE.md
│   ├── codex/
│   │   └── AGENTS.md
│   └── copilot/
│       └── copilot-instructions.md
└── rules/
    ├── fundamental/
    │   ├── lesson_learned_instruction.md
    │   ├── plan_template_instruction.md
    │   ├── task_objective_instruction.md
    │   └── project_structure/
    │       ├── project-level.md
    │       └── submodule-level.md
    └── additional/
        ├── task_objective.md
        └── lesson_learned/
            └── INDEX.md

# agent-setup

`agent-setup` is a command-line installer for shared AI coding-agent instructions. It installs packaged core rules, agent adapters, and project rules without requiring Python code to be added to the target project.

## Install the command

Choose one installation method below. The first step only installs the `agent-setup` command; it does not write instructions into your project.

### Windows

From GitHub:

```powershell
py -m pip install "git+https://github.com/ArthurLiaoFY/agent-setup.git"
```


With uv:

```powershell
cd C:\path\to\agent-setup
uv tool install .
```


If `agent-setup` is not found after installation, restart the terminal and confirm that the Python Scripts directory or uv tools directory is included in `PATH`.

### Linux / macOS

From GitHub:

```bash
python3 -m pip install "git+https://github.com/ArthurLiaoFY/agent-setup.git"
```

With uv:

```bash
cd /path/to/agent-setup
uv tool install .
```

## Install instructions into a project

After installing the command, change to the target project directory.

**Windows (PowerShell):**

```powershell
cd C:\path\to\project
agent-setup install --claude
```

**Linux / macOS:**

```bash
cd /path/to/project
agent-setup install --claude
```

This creates:

```text
/path/to/project/CLAUDE.md
```

It also creates the shared rules used by the adapter:

```text
/path/to/project/.agent_rules/
├── CORE.md
├── fundamental/
└── additional/
```

For GitHub Copilot:

```bash
agent-setup install --copilot
```

This creates:

```text
/path/to/project/.github/copilot-instructions.md
```

Copilot also receives the shared rules under `/path/to/project/.agent_rules/`.

For Codex:

```bash
agent-setup install --codex
```

This creates:

```text
/path/to/project/AGENTS.md
```

Codex also receives:

```text
/path/to/project/.agent_rules/
├── CORE.md
├── fundamental/
└── additional/
```

Only one Agent profile can be selected per command:

```bash
agent-setup install --claude
```

If the OpenSpec CLI is missing, `agent-setup install` installs the official standalone CLI in the
user's local binary directory (no Node.js or shell profile changes required). See the
[OpenSpec installation docs](https://github.com/Fission-AI/OpenSpec/blob/main/docs/installation.md)
for details. For a project target, agent-setup initializes OpenSpec in that project and installs
the core workflow skills for the selected profile. This also creates the project's `openspec/`
specification structure. For `--global`, agent-setup installs Claude's OpenSpec skills globally.
OpenSpec owns these skill and specification files; `agent-setup uninstall` does not remove them.

The installed CORE rules keep implementation plans and specifications separate. When you ask an
Agent to define or update a specification, it uses the OpenSpec proposal skill. The `openspec init`
output shows the invocation syntax for the selected Agent.

Run the command separately for each Agent:

```bash
agent-setup install --codex /path/to/project
agent-setup install --copilot /path/to/project
```

Install Claude instructions in the current user's Claude configuration directory:

```bash
agent-setup install --claude --global
```

Reinstallation keeps existing project-specific `.agent_rules/additional/` files. Adapter, `CORE.md`,
and `fundamental/` files are central-managed. Existing unowned files are preserved. Files previously
installed by this tool are updated only when their contents still match the installation manifest.
The first install after upgrading from a release that included `additional/plan_template.md` or
`additional/lesson_learned.md` removes unchanged copies of those retired files. Modified copies are
preserved and removed from the installation manifest.

## Manage the installation

```bash
agent-setup status /path/to/project
agent-setup plan add "Optimize installer" /path/to/project
agent-setup lesson add "Installer rollback" --trigger "When handling installer rollback" --rule "Restore prior files if an installation step fails" /path/to/project
agent-setup lesson sync /path/to/project
agent-setup uninstall /path/to/project
```

Plan and lesson files receive sequential identifiers. New lessons require a trigger and a short
prevention rule. The lesson command updates `INDEX.md`; `lesson sync` rebuilds it after lesson edits.
Uninstall removes unchanged managed files and preserves files that users have modified.

## Rebuild after updating Agent resources

Shared behavior lives in `src/agent_setup/resources/core/CORE.md`. Tool-specific entry points live under `src/agent_setup/resources/adapters/`. After changing them, run the following from the repository root:

```bash
uv run pytest -q
uv build
ls -l dist
```

The build creates a wheel and source distribution containing all resources:

```text
dist/agent_setup-<version>.whl
dist/agent_setup-<version>.tar.gz
```

To replace an existing local uv tool installation:

```bash
uv tool install --force .
```

If the project version in `pyproject.toml` is changed, rebuild with the same command:

```bash
uv build
```
