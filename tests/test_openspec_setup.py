from io import BytesIO
from pathlib import Path
import subprocess

import pytest

from agent_setup.installer import InstallError
from agent_setup.openspec_setup import ensure_openspec_cli, initialize_openspec


def test_missing_openspec_cli_installs_official_standalone(monkeypatch, tmp_path: Path) -> None:
    urls = []
    calls = []
    monkeypatch.setattr(
        "agent_setup.openspec_setup.shutil.which",
        lambda name: "/bin/sh" if name == "sh" else None,
    )
    monkeypatch.setattr("agent_setup.openspec_setup.sys.platform", "darwin")
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    def fake_urlopen(url, timeout):
        urls.append((url, timeout))
        return BytesIO(b"official installer")

    def fake_run(command, **kwargs):
        calls.append((command, kwargs))
        if command == ["/bin/sh"]:
            installed = tmp_path / ".local" / "bin" / "openspec"
            installed.parent.mkdir(parents=True)
            installed.touch()
            return subprocess.CompletedProcess(command, 0, "CLI installed\n", "")
        if command[-1] == "--version":
            return subprocess.CompletedProcess(command, 0, "OpenSpec 2.1.0\n", "")
        return subprocess.CompletedProcess(command, 0, "--tools --scope --profile --no-animation", "")

    monkeypatch.setattr("agent_setup.openspec_setup.urlopen", fake_urlopen)
    monkeypatch.setattr("agent_setup.openspec_setup.subprocess.run", fake_run)

    assert ensure_openspec_cli() == (
        str(tmp_path / ".local" / "bin" / "openspec"),
        "CLI installed\n",
        "",
    )
    assert urls[0][0].endswith("/scripts/binary/install.sh")
    assert calls[0][1]["input"] == "official installer"
    assert calls[1][0][-1] == "--version"
    assert calls[2][0][-2:] == ["init", "--help"]


def test_failed_openspec_installer_reports_failure(monkeypatch) -> None:
    monkeypatch.setattr("agent_setup.openspec_setup.sys.platform", "linux")
    monkeypatch.setattr(
        "agent_setup.openspec_setup.shutil.which",
        lambda name: "/bin/sh" if name == "sh" else None,
    )
    monkeypatch.setattr("agent_setup.openspec_setup.urlopen", lambda *args, **kwargs: BytesIO(b"script"))
    monkeypatch.setattr(
        "agent_setup.openspec_setup.subprocess.run",
        lambda command, **kwargs: subprocess.CompletedProcess(command, 2, "", "installer error"),
    )

    with pytest.raises(InstallError, match="Official OpenSpec CLI installation failed"):
        ensure_openspec_cli()


def test_existing_openspec_cli_checks_init_options(monkeypatch) -> None:
    calls = []

    def fake_run(command, **kwargs):
        calls.append(command)
        if command[-1] == "--version":
            return subprocess.CompletedProcess(command, 0, "OpenSpec 2.1.0\n", "")
        options = "--tools --scope --profile --no-animation"
        return subprocess.CompletedProcess(command, 0, options, "")

    monkeypatch.setattr("agent_setup.openspec_setup.shutil.which", lambda _: "/bin/openspec")
    monkeypatch.setattr("agent_setup.openspec_setup.subprocess.run", fake_run)

    assert ensure_openspec_cli() == ("/bin/openspec", "", "")
    assert calls == [
        ["/bin/openspec", "--version"],
        ["/bin/openspec", "init", "--help"],
    ]


def test_project_setup_maps_profile_and_preserves_existing_tools(
    tmp_path: Path,
    monkeypatch,
) -> None:
    marker = tmp_path / ".agents" / "skills" / ".openspec-target"
    marker.parent.mkdir(parents=True)
    marker.write_text("claude own-files\ncodex\n", encoding="utf-8")
    calls = []
    call_options = []

    def fake_run(command, **kwargs):
        calls.append(command)
        call_options.append(kwargs)
        return subprocess.CompletedProcess(command, 0, "Setup complete\n", "")

    monkeypatch.setattr("agent_setup.openspec_setup.subprocess.run", fake_run)

    output = initialize_openspec(
        "copilot",
        tmp_path,
        scope="project",
        executable="/bin/openspec",
    )

    assert output == ("Setup complete\n", "")
    assert calls == [[
        "/bin/openspec",
        "init",
        str(tmp_path),
        "--tools",
        "claude,codex,github-copilot",
        "--scope",
        "project",
        "--profile",
        "core",
        "--no-animation",
    ]]
    assert call_options[0]["stdin"] == subprocess.DEVNULL


def test_global_setup_uses_and_removes_temporary_project_root(
    tmp_path: Path,
    monkeypatch,
) -> None:
    home = tmp_path / "home"
    marker = home / ".agents" / "skills" / ".openspec-target"
    marker.parent.mkdir(parents=True)
    marker.write_text("codex\n", encoding="utf-8")
    monkeypatch.setattr(Path, "home", lambda: home)
    calls = []
    temporary_targets = []

    def fake_run(command, **kwargs):
        calls.append(command)
        temporary_target = Path(command[2])
        temporary_targets.append(temporary_target)
        (temporary_target / "openspec").mkdir()
        (home / ".agents" / "skills" / "openspec-propose").mkdir()
        return subprocess.CompletedProcess(command, 0, "Global skills installed\n", "")

    monkeypatch.setattr("agent_setup.openspec_setup.subprocess.run", fake_run)

    output = initialize_openspec(
        "claude",
        home / ".claude",
        scope="global",
        executable="/bin/openspec",
    )

    assert output == ("Global skills installed\n", "")
    assert calls[0][3:8] == ["--tools", "claude,codex", "--scope", "global", "--profile"]
    assert len(temporary_targets) == 1
    assert not temporary_targets[0].exists()
    assert (home / ".agents" / "skills" / "openspec-propose").is_dir()
