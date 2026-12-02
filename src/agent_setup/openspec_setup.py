from __future__ import annotations

from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.error import URLError
from urllib.request import urlopen

from .installer import InstallError

PROFILE_TOOL_IDS = {
    "claude": "claude",
    "codex": "codex",
    "copilot": "github-copilot",
}

REQUIRED_INIT_OPTIONS = (
    "--tools",
    "--scope",
    "--profile",
    "--no-animation",
)
INSTALL_SH_URL = "https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/scripts/binary/install.sh"
INSTALL_PS1_URL = "https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/scripts/binary/install.ps1"


def ensure_openspec_cli() -> tuple[str, str, str]:
    executable = shutil.which("openspec")
    if executable is None:
        installer_stdout, installer_stderr = _install_standalone_cli()
        executable = shutil.which("openspec") or _expected_install_path()
        if not Path(executable).is_file():
            raise InstallError(
                "The OpenSpec standalone installer completed but the CLI was not found. "
                "Check the installer output and PATH, then run agent-setup again."
            )
    else:
        installer_stdout, installer_stderr = "", ""

    executable = str(executable)
    version = _run([executable, "--version"])
    if version.returncode != 0:
        raise InstallError(_command_error("OpenSpec CLI check failed", version))

    help_result = _run([executable, "init", "--help"])
    if help_result.returncode != 0:
        raise InstallError(_command_error("OpenSpec init check failed", help_result))
    missing = [option for option in REQUIRED_INIT_OPTIONS if option not in help_result.stdout]
    if missing:
        raise InstallError(
            "The installed OpenSpec CLI does not support the setup options required "
            f"by agent-setup: {', '.join(missing)}. Upgrade OpenSpec and run agent-setup again."
        )
    return executable, installer_stdout, installer_stderr


def _install_standalone_cli() -> tuple[str, str]:
    if sys.platform == "win32":
        installer_url = INSTALL_PS1_URL
        shell = shutil.which("powershell") or shutil.which("powershell.exe")
        if shell is None:
            raise InstallError("PowerShell is required to install the OpenSpec CLI on Windows.")
    elif sys.platform.startswith(("darwin", "linux")):
        installer_url = INSTALL_SH_URL
        shell = shutil.which("sh") or "/bin/sh"
    else:
        raise InstallError(f"Automatic OpenSpec CLI installation is not supported on {sys.platform}.")

    try:
        with urlopen(installer_url, timeout=60) as response:
            installer = response.read()
    except (OSError, URLError) as error:
        raise InstallError(f"Could not download the official OpenSpec installer: {error}") from error

    if sys.platform == "win32":
        try:
            with tempfile.NamedTemporaryFile(suffix=".ps1", delete=False) as script_file:
                script_file.write(installer)
                script_path = Path(script_file.name)
            result = subprocess.run(
                [
                    shell,
                    "-NoProfile",
                    "-NonInteractive",
                    "-ExecutionPolicy",
                    "Bypass",
                    "-File",
                    str(script_path),
                ],
                capture_output=True,
                text=True,
                check=False,
                stdin=subprocess.DEVNULL,
            )
        except OSError as error:
            raise InstallError(f"Could not run the official OpenSpec installer: {error}") from error
        finally:
            if "script_path" in locals():
                script_path.unlink(missing_ok=True)
    else:
        try:
            result = subprocess.run(
                [shell],
                input=installer.decode("utf-8"),
                capture_output=True,
                text=True,
                check=False,
            )
        except (OSError, UnicodeError) as error:
            raise InstallError(f"Could not run the official OpenSpec installer: {error}") from error

    if result.returncode != 0:
        raise InstallError(_command_error("Official OpenSpec CLI installation failed", result))
    return result.stdout, result.stderr


def _expected_install_path() -> Path:
    configured_dir = os.environ.get("OPENSPEC_INSTALL_DIR")
    if configured_dir:
        directory = Path(configured_dir).expanduser()
    elif sys.platform == "win32":
        local_app_data = os.environ.get("LOCALAPPDATA")
        if not local_app_data:
            return Path("openspec.exe")
        directory = Path(local_app_data) / "Programs" / "openspec"
    else:
        directory = Path.home() / ".local" / "bin"
    return directory / ("openspec.exe" if sys.platform == "win32" else "openspec")


def initialize_openspec(
    profile: str,
    target: Path,
    *,
    scope: str,
    executable: str,
) -> tuple[str, str]:
    tool_id = PROFILE_TOOL_IDS.get(profile)
    if tool_id is None:
        raise InstallError(f"Unsupported OpenSpec profile: {profile}")
    if scope not in {"project", "global"}:
        raise InstallError(f"Unsupported OpenSpec skill scope: {scope}")

    if scope == "project":
        init_target = target
        marker = target / ".agents" / "skills" / ".openspec-target"
        result = _run(_init_command(executable, init_target, scope, _target_tools(marker, tool_id)))
        if result.returncode != 0:
            raise InstallError(_command_error("OpenSpec project setup failed", result))
        return result.stdout, result.stderr

    global_marker = Path.home() / ".agents" / "skills" / ".openspec-target"
    tools = _target_tools(global_marker, tool_id)
    with tempfile.TemporaryDirectory(prefix="agent-setup-openspec-") as temporary:
        init_target = Path(temporary)
        result = _run(_init_command(executable, init_target, scope, tools))
        if result.returncode != 0:
            raise InstallError(_command_error("OpenSpec global setup failed", result))
    return result.stdout, result.stderr


def _init_command(executable: str, target: Path, scope: str, tools: list[str]) -> list[str]:
    return [
        executable,
        "init",
        str(target),
        "--tools",
        ",".join(tools),
        "--scope",
        scope,
        "--profile",
        "core",
        "--no-animation",
    ]


def _target_tools(marker: Path, required_tool: str) -> list[str]:
    tools = {required_tool}
    if not marker.is_symlink() and marker.is_file():
        try:
            marker.resolve().relative_to(_marker_root(marker).resolve())
            contents = marker.read_text(encoding="utf-8")
        except (OSError, UnicodeError, ValueError):
            contents = ""
        for line in contents.splitlines():
            parts = line.strip().split()
            if parts and re.fullmatch(r"[a-z][a-z0-9-]*", parts[0]):
                tools.add(parts[0])
    return sorted(tools)


def _marker_root(marker: Path) -> Path:
    return marker.parents[2]


def _run(command: list[str]) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
            stdin=subprocess.DEVNULL,
        )
    except OSError as error:
        raise InstallError(f"Cannot run OpenSpec CLI: {error}") from error


def _command_error(message: str, result: subprocess.CompletedProcess[str]) -> str:
    details = "\n".join(part.strip() for part in (result.stdout, result.stderr) if part.strip())
    suffix = f"\n{details}" if details else ""
    return f"{message} (exit code {result.returncode}).{suffix}"
