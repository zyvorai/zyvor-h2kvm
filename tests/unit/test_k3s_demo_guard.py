"""The k3s demo scripts must not remove, or install over, a cluster they did not create."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
MARKER = "var/lib/h2kvm/k3s-installed-by-h2kvm"


def _stub(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"#!/bin/sh\n{body}\n")
    path.chmod(0o755)


@pytest.fixture
def host(tmp_path):
    """A fake host: its own filesystem root and stubbed cluster tools."""
    root = tmp_path / "root"
    log = tmp_path / "calls.log"
    _stub(root / "usr/local/bin/k3s-uninstall.sh", f"echo uninstall >> '{log}'")
    _stub(tmp_path / "bin/kubectl", "exit 1")
    _stub(tmp_path / "bin/curl", f"echo curl >> '{log}'; echo true")
    env = dict(
        os.environ,
        K3S_ROOT=str(root),
        H2KVM_WORKDIR=str(tmp_path / "work"),
        PATH=f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}",
    )

    def run(script, *args, **extra):
        return subprocess.run(
            [shutil.which("bash"), str(SCRIPTS / script), *args],
            cwd=tmp_path,
            env=dict(env, **extra),
            capture_output=True,
            text=True,
            timeout=60,
        )

    def calls():
        return log.read_text() if log.exists() else ""

    return tmp_path, root, run, calls


def test_cleanup_keeps_a_preexisting_k3s(host):
    _, _, run, calls = host
    result = run("setup-k3s-demo.sh", "--cleanup")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "uninstall" not in calls()


def test_cleanup_removes_k3s_the_script_installed(host):
    _, root, run, calls = host
    marker = root / MARKER
    marker.parent.mkdir(parents=True)
    marker.touch()
    result = run("setup-k3s-demo.sh", "--cleanup")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "uninstall" in calls()
    assert not marker.exists()


def test_cleanup_dry_run_changes_nothing(host):
    _, root, run, calls = host
    marker = root / MARKER
    marker.parent.mkdir(parents=True)
    marker.touch()
    result = run("setup-k3s-demo.sh", "--cleanup", DRY_RUN="true")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "uninstall" not in calls()
    assert marker.exists()


def test_demo_stops_when_a_cluster_exists_but_does_not_answer(host):
    tmp_path, root, run, calls = host
    disk = tmp_path / "vm.vmdk"
    disk.write_bytes(b"x")
    result = run("demo-k3s.sh", str(disk))
    assert result.returncode != 0
    assert "Not installing over an existing cluster" in result.stderr
    assert "curl" not in calls()
    assert not (root / MARKER).exists()


def test_demo_dry_run_installs_nothing(host):
    tmp_path, _, run, calls = host
    disk = tmp_path / "vm.vmdk"
    disk.write_bytes(b"x")
    result = run("demo-k3s.sh", "--dry-run", str(disk))
    assert result.returncode == 0, result.stdout + result.stderr
    assert calls() == ""
    assert not (tmp_path / "work").exists()
