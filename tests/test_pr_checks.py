import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
ACTION = ROOT / ".github/actions/pr-test"


def test_single_pr_workflow():
    workflows = ROOT / ".github/workflows"
    triggers = [
        path.name
        for path in workflows.glob("*.y*ml")
        if "  pull_request:" in path.read_text().splitlines()
    ]
    assert triggers == ["evidence.yml"]
    checks = (workflows / "evidence.yml").read_text()
    for job in ("compare", "baseline", "test"):
        assert f"  {job}:" in checks.splitlines()
    assert "uses: ./.github/actions/pr-test" in checks


@pytest.mark.skipif(not shutil.which("git"), reason="requires Git")
def test_dashboard_scope_from_shallow_merge(tmp_path, monkeypatch):
    script = ACTION / "dashboard.sh"
    repo = tmp_path / "source"
    repo.mkdir()
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()

    def commit(name):
        git("add", ".")
        git("commit", "-qm", name)
        return git("rev-parse", "HEAD")

    git("init", "-q", "-b", "target")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.org")
    (repo / "dashboard").mkdir()
    page = repo / "dashboard/page"
    page.write_text("page")
    fork = commit("fork")
    (repo / "icon.png").touch()
    base = commit("target only")
    git("switch", "-qc", "topic", fork)
    (repo / "README.md").touch()
    docs = commit("docs")
    page.rename(repo / "moved")
    renamed = commit("move out of dashboard")
    git("switch", "-q", "target")
    git("merge", "-q", "--no-edit", "topic")
    merge = git("rev-parse", "HEAD")

    checkout = tmp_path / "checkout"
    git("clone", "-q", "--depth=1", repo.as_uri(), str(checkout))
    mise = tmp_path / "mise"
    mise.write_text('#!/bin/sh\necho "$@"\n')
    mise.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path}:{os.environ['PATH']}")
    monkeypatch.setenv("BASE", base)
    monkeypatch.setenv("GITHUB_SHA", merge)

    def run(head):
        monkeypatch.setenv("HEAD_SHA", head)
        return subprocess.check_output(["bash", script], cwd=checkout, text=True)

    assert "dashboard/check" in run(renamed)
    assert "dashboard/check" not in run(docs)
    with pytest.raises(subprocess.CalledProcessError):
        run("missing")
