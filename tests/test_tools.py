"""Verify helper scripts under tools/ stay in sync with integration constants."""
from __future__ import annotations

import importlib.util
from pathlib import Path

from custom_components.crestron_pac2m import const

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_tool(name: str):
    path = REPO_ROOT / "tools" / name
    spec = importlib.util.spec_from_file_location(f"_tool_{path.stem}", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_rollback_reads_integration_const():
    mod = _load_tool("crestron_rollback.py")
    assert mod._CONST is not None
    assert mod.CRESTRON_IP == const.DEFAULT_HOST
    assert mod.CONSOLE_PORT == const.CONSOLE_PORT
    assert mod.CIP_ID == const.CIP_ID
    assert mod.CIP_PORT == str(const.CRESTRON_PORT)
    assert mod.REBOOT_SETTLE_SECONDS == const.REBOOT_SETTLE_SECONDS
    assert mod.CONSOLE_BACK_SECONDS == const.CONSOLE_BACK_SECONDS
    assert mod.WAIT_ONLINE_SECONDS == const.WAIT_READY_SECONDS
    assert mod.POLL_SECONDS == const.POLL_SECONDS


def test_probe4_and_theater_restore_read_integration_const():
    theater_joins = [join for join, _eid, _kind, room, _label in const.LIGHTS if room == "Theater"]

    probe4 = _load_tool("crestron_probe4.py")
    assert probe4._CONST is not None
    assert probe4.CRESTRON_IP == const.DEFAULT_HOST
    assert probe4.CRESTRON_PORT == const.CRESTRON_PORT
    assert probe4.FEEDBACK_PORT == const.LISTEN_PORT
    assert probe4.SRC_PORT == const.SOURCE_PORT
    assert probe4.CONSOLE_PORT == const.CONSOLE_PORT
    assert probe4.THEATER_JOINS == theater_joins
    assert probe4.PRIME_JOIN == theater_joins[-1]

    restore = _load_tool("crestron_theater_restore.py")
    assert restore._CONST is not None
    assert restore.CRESTRON_IP == const.DEFAULT_HOST
    assert restore.CRESTRON_PORT == const.CRESTRON_PORT
    assert restore.FEEDBACK_PORT == const.LISTEN_PORT
    assert restore.SRC_PORT == const.SOURCE_PORT
    assert restore.CONSOLE_PORT == const.CONSOLE_PORT
    assert restore.PRIME_JOIN == theater_joins[-1]
    assert list(restore.RESTORE_LEVELS) == theater_joins
