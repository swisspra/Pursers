from __future__ import annotations

import fcntl
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

import tmp_janitor  # noqa: E402


@pytest.fixture(autouse=True)
def isolate_current_process_temp_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep the pytest temp base from pinning every candidate below it."""
    for name in ("TMPDIR", "TMP", "TEMP", "TEMPDIR", "PYTEST_DEBUG_TEMPROOT"):
        monkeypatch.delenv(name, raising=False)


def completed(returncode: int = 0, stdout: str = "", stderr: str = "") -> SimpleNamespace:
    return SimpleNamespace(returncode=returncode, stdout=stdout, stderr=stderr)


def idle_runner(command: list[str], **_kwargs: object) -> SimpleNamespace:
    if Path(command[0]).name == "lsof":
        return completed(returncode=1)
    if command[0] == "/bin/ps":
        return completed(stdout="1 /sbin/launchd\n")
    raise AssertionError(command)


def only_process(pid: int):
    """Run the real probes, but let the process scan see only one pid.

    The janitor scans every process on the machine. A seat running these same
    tests concurrently owns holder processes that also qualify, and whichever
    the scan meets first becomes the reason, so the pid assertion failed
    intermittently. The real ps still runs; only foreign rows are dropped.
    """

    def runner(command: list[str], **kwargs: object):
        result = subprocess.run(command, **kwargs)
        if command[0] == "/bin/ps":
            rows = [
                line for line in result.stdout.splitlines()
                if line.lstrip().split(" ", 1)[0] == str(pid)
            ]
            result = subprocess.CompletedProcess(
                result.args, result.returncode, "\n".join(rows) + "\n", result.stderr
            )
        return result

    return runner


def make_old(path: Path, *, seconds: int = 7_200) -> None:
    timestamp = time.time() - seconds
    for current in [*path.rglob("*"), path]:
        os.utime(current, (timestamp, timestamp), follow_symlinks=False)


def test_in_use_check_refuses_a_live_directory(tmp_path: Path) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir(parents=True)
    (candidate / "payload").write_text("data", encoding="utf-8")
    make_old(candidate)

    holder = subprocess.Popen(
        [
            sys.executable,
            "-c",
            "import sys,time; f=open(sys.argv[1]); print('ready', flush=True); time.sleep(30)",
            str(candidate / "payload"),
        ],
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert holder.stdout is not None
        assert holder.stdout.readline().strip() == "ready"
        inspection = tmp_janitor.inspect_candidate(
            candidate, older_than_seconds=3_600
        )
        assert inspection.selected is False
        assert "in use" in inspection.reason
    finally:
        holder.terminate()
        holder.wait(timeout=10)


def test_delete_refuses_process_with_cwd_exactly_at_candidate(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)
    environment = os.environ.copy()
    for name in ("TMPDIR", "TMP", "TEMP", "TEMPDIR", "PYTEST_DEBUG_TEMPROOT"):
        environment.pop(name, None)

    holder = subprocess.Popen(
        [
            sys.executable,
            "-c",
            "import time; print('ready', flush=True); time.sleep(30)",
        ],
        cwd=candidate,
        env=environment,
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert holder.stdout is not None
        assert holder.stdout.readline().strip() == "ready"
        assert tmp_janitor.run(
            [candidate], older_than_seconds=3_600, delete=True
        ) == 0
        assert candidate.is_dir()
        output = capsys.readouterr().out
        assert f"SKIP {candidate}" in output
        assert "in use" in output
        assert "working directory" in output
    finally:
        holder.terminate()
        holder.wait(timeout=10)


def test_partial_lsof_positive_result_is_active(tmp_path: Path) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)
    calls = 0

    def partial_runner(
        command: list[str], **_kwargs: object
    ) -> SimpleNamespace:
        nonlocal calls
        if Path(command[0]).name == "lsof":
            calls += 1
            if calls == 2:
                return completed(returncode=1, stdout="p123\nfcwd\n")
        return idle_runner(command)

    result = tmp_janitor.inspect_candidate(
        candidate, older_than_seconds=3_600, runner=partial_runner
    )

    assert result.selected is False
    assert "inside the root" in result.reason


def test_dry_run_deletes_nothing_and_reports_exact_candidate(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    (candidate / "payload").write_bytes(b"payload")
    make_old(candidate)

    assert tmp_janitor.run(
        [candidate], older_than_seconds=3_600, delete=False, runner=idle_runner
    ) == 0

    assert candidate.is_dir()
    output = capsys.readouterr().out
    assert f"WOULD_DELETE {candidate}" in output
    assert "would_reclaim_bytes=" in output
    assert "candidates=1" in output


def test_age_rule_selects_only_old_trees(tmp_path: Path) -> None:
    old = tmp_path / "old"
    recent = tmp_path / "recent"
    old.mkdir()
    recent.mkdir()
    (old / "payload").write_text("old", encoding="utf-8")
    (recent / "payload").write_text("recent", encoding="utf-8")
    now = time.time()
    make_old(old, seconds=7_200)

    old_result = tmp_janitor.inspect_candidate(
        old, older_than_seconds=3_600, now=now, runner=idle_runner
    )
    recent_result = tmp_janitor.inspect_candidate(
        recent, older_than_seconds=3_600, now=now, runner=idle_runner
    )

    assert old_result.selected is True
    assert recent_result.selected is False
    assert "only" in recent_result.reason


def test_symlink_root_is_never_selected(tmp_path: Path) -> None:
    target = tmp_path / "target"
    target.mkdir()
    link = tmp_path / "link"
    link.symlink_to(target, target_is_directory=True)

    result = tmp_janitor.inspect_candidate(
        link, older_than_seconds=0, runner=idle_runner
    )

    assert result.selected is False
    assert "symlink" in result.reason


def test_unknown_process_state_fails_closed(tmp_path: Path) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)

    def unavailable(_command: list[str], **_kwargs: object) -> SimpleNamespace:
        raise FileNotFoundError("probe unavailable")

    result = tmp_janitor.inspect_candidate(
        candidate, older_than_seconds=3_600, runner=unavailable
    )

    assert result.selected is False
    assert "cannot run in-use probes" in result.reason


def test_live_temp_environment_refuses_dormant_directory() -> None:
    candidate = (
        Path.home()
        / ".cache"
        / "pursers-tmp-janitor-tests"
        / f"dormant-{os.getpid()}-{time.time_ns()}"
    )
    candidate.mkdir(parents=True)
    make_old(candidate)

    environment = os.environ.copy()
    environment["TMPDIR"] = str(candidate)
    holder = subprocess.Popen(
        [
            sys.executable,
            "-c",
            "import time; print('ready', flush=True); time.sleep(30)",
        ],
        env=environment,
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert holder.stdout is not None
        assert holder.stdout.readline().strip() == "ready"
        result = tmp_janitor.inspect_candidate(
            candidate, older_than_seconds=3_600, runner=only_process(holder.pid)
        )
    finally:
        holder.terminate()
        holder.wait(timeout=10)
        shutil.rmtree(candidate, ignore_errors=True)

    assert result.selected is False
    assert f"live pid {holder.pid}" in result.reason


def test_delete_refuses_live_relative_temp_environment(
    capsys: pytest.CaptureFixture[str],
) -> None:
    test_root = (
        Path.home()
        / ".cache"
        / "pursers-tmp-janitor-tests"
        / f"relative-{os.getpid()}-{time.time_ns()}"
    )
    candidate = test_root / "seat-cache"
    candidate.mkdir(parents=True)
    make_old(candidate)

    environment = os.environ.copy()
    for name in ("TMPDIR", "TMP", "TEMP", "TEMPDIR", "PYTEST_DEBUG_TEMPROOT"):
        environment.pop(name, None)
    environment["TMPDIR"] = candidate.name
    holder = subprocess.Popen(
        [
            sys.executable,
            "-c",
            "import time; print('ready', flush=True); time.sleep(30)",
        ],
        cwd=candidate.parent,
        env=environment,
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert holder.stdout is not None
        assert holder.stdout.readline().strip() == "ready"
        assert tmp_janitor.run(
            [candidate],
            older_than_seconds=3_600,
            delete=True,
            runner=only_process(holder.pid),
        ) == 0
        assert candidate.is_dir()
        output = capsys.readouterr().out
        assert f"SKIP {candidate}" in output
        assert f"live pid {holder.pid}" in output
        assert "reclaimed_bytes=0 candidates=0" in output
    finally:
        holder.terminate()
        holder.wait(timeout=10)
        shutil.rmtree(test_root, ignore_errors=True)


def test_relative_temp_environment_from_process_probe_fails_closed(
    tmp_path: Path,
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)

    def unavailable_cwd_runner(
        command: list[str], **_kwargs: object
    ) -> SimpleNamespace:
        if Path(command[0]).name == "lsof":
            return completed(returncode=1)
        if command[0] == "/bin/ps":
            return completed(stdout="123 runner TMPDIR=seat-cache\n")
        raise AssertionError(command)

    result = tmp_janitor.inspect_candidate(
        candidate,
        older_than_seconds=3_600,
        runner=unavailable_cwd_runner,
    )

    assert result.selected is False
    assert "in-use state unknown" in result.reason
    assert "live pid 123 has a relative temp environment" in result.reason
    assert "cannot be proven" in result.reason


@pytest.mark.parametrize("relative", [False, True])
def test_delete_refuses_current_process_temp_environment(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    relative: bool,
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)
    for name in ("TMPDIR", "TMP", "TEMP", "TEMPDIR", "PYTEST_DEBUG_TEMPROOT"):
        monkeypatch.delenv(name, raising=False)
    if relative:
        monkeypatch.chdir(candidate.parent)
        monkeypatch.setenv("TMPDIR", candidate.name)
    else:
        monkeypatch.setenv("TMPDIR", str(candidate))

    def self_environment_runner(
        command: list[str], **_kwargs: object
    ) -> SimpleNamespace:
        if Path(command[0]).name == "lsof":
            return completed(returncode=1)
        if command[0] == "/bin/ps":
            return completed(stdout=f"{os.getpid()} runner TMPDIR=ignored\n")
        raise AssertionError(command)

    assert tmp_janitor.run(
        [candidate],
        older_than_seconds=3_600,
        delete=True,
        runner=self_environment_runner,
    ) == 0

    assert candidate.is_dir()
    output = capsys.readouterr().out
    assert f"SKIP {candidate}" in output
    assert "current process TMPDIR overlaps this root" in output
    assert "reclaimed_bytes=0 candidates=0" in output


def test_delete_refuses_ambiguous_live_temp_environment(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    candidate = tmp_path / "seat cache"
    candidate.mkdir()
    make_old(candidate)

    def live_environment_runner(
        command: list[str], **_kwargs: object
    ) -> SimpleNamespace:
        if Path(command[0]).name == "lsof":
            return completed(returncode=1)
        if command[0] == "/bin/ps":
            return completed(stdout=f"123 runner TMPDIR={candidate}\n")
        raise AssertionError(command)

    assert tmp_janitor.run(
        [candidate],
        older_than_seconds=3_600,
        delete=True,
        runner=live_environment_runner,
    ) == 0

    assert candidate.is_dir()
    output = capsys.readouterr().out
    assert f"SKIP {candidate}" in output
    assert "ambiguous in process environment output" in output
    assert "reclaimed_bytes=0 candidates=0" in output


def test_temp_environment_comparison_normalizes_lexical_aliases(
    tmp_path: Path,
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)
    lexical_alias = candidate.parent / "alias-parent" / ".." / candidate.name

    def live_environment_runner(
        command: list[str], **_kwargs: object
    ) -> SimpleNamespace:
        if Path(command[0]).name == "lsof":
            return completed(returncode=1)
        if command[0] == "/bin/ps":
            return completed(stdout=f"123 runner TMPDIR={lexical_alias}\n")
        raise AssertionError(command)

    result = tmp_janitor.inspect_candidate(
        candidate,
        older_than_seconds=3_600,
        runner=live_environment_runner,
    )

    assert result.selected is False
    assert "live pid 123" in result.reason


def test_temp_environment_comparison_resolves_whitespace_symlink_alias(
    tmp_path: Path,
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    make_old(candidate)
    alias = tmp_path / "seat alias"
    alias.symlink_to(candidate, target_is_directory=True)

    def live_environment_runner(
        command: list[str], **_kwargs: object
    ) -> SimpleNamespace:
        if Path(command[0]).name == "lsof":
            return completed(returncode=1)
        if command[0] == "/bin/ps":
            return completed(stdout=f"123 runner TMPDIR={alias} PATH=/bin\n")
        raise AssertionError(command)

    result = tmp_janitor.inspect_candidate(
        candidate,
        older_than_seconds=3_600,
        runner=live_environment_runner,
    )

    assert result.selected is False
    assert "live pid 123" in result.reason


def test_exited_owner_pid_does_not_pin_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    (candidate / tmp_janitor.OWNER_FILE).write_text("987654321\n", encoding="ascii")
    make_old(candidate)

    def exited(_pid: int, _signal: int) -> None:
        raise ProcessLookupError

    monkeypatch.setattr(tmp_janitor.os, "kill", exited)
    result = tmp_janitor.inspect_candidate(
        candidate, older_than_seconds=3_600, runner=idle_runner
    )

    assert result.selected is True


def test_delete_unlinks_internal_symlink_without_touching_target(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    protected = outside / "protected"
    protected.write_text("keep", encoding="utf-8")
    candidate = tmp_path / "seat-cache"
    candidate.mkdir()
    (candidate / "outside-link").symlink_to(outside, target_is_directory=True)
    make_old(candidate)

    assert tmp_janitor.run(
        [candidate], older_than_seconds=3_600, delete=True, runner=idle_runner
    ) == 0

    assert not candidate.exists()
    assert protected.read_text(encoding="utf-8") == "keep"
    output = capsys.readouterr().out
    assert f"DELETED {candidate}" in output
    assert "reclaimed_bytes=" in output


def test_discovery_selects_only_known_direct_review_and_gate_roots(
    tmp_path: Path,
) -> None:
    expected = [
        tmp_path / "pursers-packaging-gate.abcdef",
        tmp_path / "pursers-review-TK-1234.abcdef",
    ]
    for candidate in expected:
        candidate.mkdir()
    (tmp_path / "pursers-fullgate-TK-1234.abcdef").mkdir()
    (tmp_path / "letta-trajectories").mkdir()
    (tmp_path / "pursers-review-").mkdir()
    nested = tmp_path / "container" / "pursers-review-TK-nested.abcdef"
    nested.mkdir(parents=True)
    outside = tmp_path / "outside"
    outside.mkdir()
    (tmp_path / "pursers-review-TK-link.abcdef").symlink_to(
        outside, target_is_directory=True
    )

    assert tmp_janitor.discover_pursers_roots(tmp_path) == expected


def test_discovery_rejects_relative_symlink_and_filesystem_root(
    tmp_path: Path,
) -> None:
    alias = tmp_path.parent / f"{tmp_path.name}-alias"
    alias.symlink_to(tmp_path, target_is_directory=True)
    try:
        with pytest.raises(ValueError, match="absolute"):
            tmp_janitor.discover_pursers_roots(Path("relative"))
        with pytest.raises(ValueError, match="symlink"):
            tmp_janitor.discover_pursers_roots(alias)
        with pytest.raises(ValueError, match="filesystem root"):
            tmp_janitor.discover_pursers_roots(Path("/"))
    finally:
        alias.unlink(missing_ok=True)


def test_held_owner_lock_keeps_old_root(
    tmp_path: Path,
) -> None:
    candidate = tmp_path / "pursers-review-TK-live.abcdef"
    candidate.mkdir()
    owner_path = candidate / tmp_janitor.OWNER_LOCK_FILE
    owner_path.write_text(
        json.dumps({"schema": 1, "pid": os.getpid()}), encoding="utf-8"
    )
    make_old(candidate)

    with owner_path.open("r+", encoding="utf-8") as owner:
        fcntl.flock(owner.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        result = tmp_janitor.inspect_candidate(
            candidate, older_than_seconds=3_600, runner=idle_runner
        )

    assert result.selected is False
    assert "owner lock" in result.reason
    assert "held" in result.reason


def test_malformed_owner_lock_fails_closed(tmp_path: Path) -> None:
    candidate = tmp_path / "pursers-review-TK-ambiguous.abcdef"
    candidate.mkdir()
    (candidate / tmp_janitor.OWNER_LOCK_FILE).write_text("not-json", encoding="utf-8")
    make_old(candidate)

    result = tmp_janitor.inspect_candidate(
        candidate, older_than_seconds=3_600, runner=idle_runner
    )

    assert result.selected is False
    assert "in-use state unknown" in result.reason
    assert f"cannot validate {tmp_janitor.OWNER_LOCK_FILE}" in result.reason


def test_symlink_substitution_during_quarantine_is_not_deleted(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    candidate = tmp_path / "pursers-review-TK-race.abcdef"
    candidate.mkdir()
    (candidate / "payload").write_text("old", encoding="utf-8")
    target = tmp_path / "protected"
    target.mkdir()
    protected = target / "keep"
    protected.write_text("keep", encoding="utf-8")
    parked = tmp_path / "parked-original"
    make_old(candidate)
    real_rename = os.rename
    substituted = False

    def replace_before_quarantine(
        source: str,
        destination: str,
        *,
        src_dir_fd: int | None = None,
        dst_dir_fd: int | None = None,
    ) -> None:
        nonlocal substituted
        if source == candidate.name and not substituted:
            substituted = True
            real_rename(candidate, parked)
            candidate.symlink_to(target, target_is_directory=True)
        real_rename(
            source,
            destination,
            src_dir_fd=src_dir_fd,
            dst_dir_fd=dst_dir_fd,
        )

    monkeypatch.setattr(tmp_janitor.os, "rename", replace_before_quarantine)

    assert tmp_janitor.run(
        [candidate], older_than_seconds=3_600, delete=True, runner=idle_runner
    ) == 0

    assert candidate.is_symlink()
    assert parked.is_dir()
    assert protected.read_text(encoding="utf-8") == "keep"
    output = capsys.readouterr().out
    assert f"SKIP {candidate}" in output
    assert "changed during quarantine" in output
    assert "reclaimed_bytes=0 candidates=0" in output


def test_live_handle_opened_immediately_before_quarantine_is_not_deleted(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    candidate = tmp_path / "pursers-review-TK-live-race.abcdef"
    candidate.mkdir()
    payload = candidate / "payload"
    payload.write_text("must survive while live", encoding="utf-8")
    make_old(candidate)
    real_rename = os.rename
    opened_fd: int | None = None

    def open_before_quarantine(
        source: str,
        destination: str,
        *,
        src_dir_fd: int | None = None,
        dst_dir_fd: int | None = None,
    ) -> None:
        nonlocal opened_fd
        if source == candidate.name and opened_fd is None:
            opened_fd = os.open(payload, os.O_RDONLY)
        real_rename(
            source,
            destination,
            src_dir_fd=src_dir_fd,
            dst_dir_fd=dst_dir_fd,
        )

    monkeypatch.setattr(tmp_janitor.os, "rename", open_before_quarantine)
    try:
        assert tmp_janitor.run(
            [candidate],
            older_than_seconds=3_600,
            delete=True,
            runner=only_process(os.getpid()),
        ) == 0
        assert candidate.is_dir()
        assert payload.read_text(encoding="utf-8") == "must survive while live"
        output = capsys.readouterr().out
        assert f"SKIP {candidate}" in output
        assert "post-quarantine safety check in use" in output
        assert "reclaimed_bytes=0 candidates=0" in output
    finally:
        if opened_fd is not None:
            os.close(opened_fd)


def test_quarantine_path_replacement_cannot_redirect_recursive_removal(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    candidate = tmp_path / "pursers-review-TK-root-race.abcdef"
    candidate.mkdir()
    (candidate / "payload").write_text("old", encoding="utf-8")
    protected = tmp_path / "protected"
    protected.mkdir()
    (protected / "keep").write_text("unrelated", encoding="utf-8")
    parked = tmp_path / "parked-intended"
    make_old(candidate)
    real_remove = tmp_janitor._remove_tree_contents
    real_rename = os.rename
    replaced = False

    def replace_quarantine_path(directory_fd: int) -> None:
        nonlocal replaced
        if not replaced:
            quarantine = next(tmp_path.glob(".pursers-tmp-janitor-*"))
            real_rename(quarantine, parked)
            real_rename(protected, quarantine)
            replaced = True
        real_remove(directory_fd)

    monkeypatch.setattr(
        tmp_janitor,
        "_remove_tree_contents",
        replace_quarantine_path,
    )

    assert tmp_janitor.run(
        [candidate], older_than_seconds=3_600, delete=True, runner=idle_runner
    ) == 0

    quarantine = next(tmp_path.glob(".pursers-tmp-janitor-*"))
    assert (quarantine / "keep").read_text(encoding="utf-8") == "unrelated"
    assert parked.is_dir()
    output = capsys.readouterr().out
    assert f"SKIP {candidate}" in output
    assert "quarantine pathname changed" in output
    assert f"DELETED {candidate}" not in output
    assert "reclaimed_bytes=0 candidates=0" in output


def test_delete_with_real_lsof_ignores_only_janitor_quarantine_handle(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    candidate = tmp_path / "abandoned-cache"
    candidate.mkdir()
    (candidate / "payload").write_bytes(b"obsolete cache" * 1024)
    make_old(candidate)
    # Real lsof sees the directory descriptor held by the removal guard.
    # Limit only ps environment rows to this test process to avoid unrelated
    # concurrent test holders; lsof still sees every real process.
    tmp_janitor.run([candidate], older_than_seconds=3600, delete=True,
                    runner=only_process(os.getpid()))
    assert not candidate.exists()
    assert "candidates=1" in capsys.readouterr().out


def test_real_lsof_still_blocks_another_process_opening_quarantined_root(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    candidate = tmp_path / "cache-opened-during-delete"
    candidate.mkdir()
    (candidate / "payload").write_text("keep")
    make_old(candidate)
    holder = None
    real_runner = only_process(os.getpid())

    def runner(command, **kwargs):
        nonlocal holder
        if Path(command[0]).name == "lsof" and ".pursers-tmp-janitor-" in command[-1] and holder is None:
            holder = subprocess.Popen(
                [sys.executable, "-c",
                 "import os,sys,time; fd=os.open(sys.argv[1],os.O_RDONLY); print('ready',flush=True); time.sleep(30)",
                 command[-1]], stdout=subprocess.PIPE, text=True,
            )
            assert holder.stdout.readline().strip() == "ready"
        return real_runner(command, **kwargs)

    try:
        tmp_janitor.run([candidate], older_than_seconds=3600, delete=True, runner=runner)
        assert (candidate / "payload").read_text() == "keep"
        assert "post-quarantine safety check in use" in capsys.readouterr().out
    finally:
        if holder is not None:
            holder.terminate()
            holder.wait(timeout=10)
