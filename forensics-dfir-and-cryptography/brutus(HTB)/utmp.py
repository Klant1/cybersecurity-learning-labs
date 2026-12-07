#!/usr/bin/env python3
"""Parse Linux binary utmp/wtmp/btmp session records into readable UTC output."""

import datetime
import struct
import sys

RECORD_FORMAT = "hi32s4s32s256shhiii4i20s"
RECORD_SIZE = struct.calcsize(RECORD_FORMAT)

RECORD_TYPES = {
    0: "EMPTY",
    1: "RUN_LVL",
    2: "BOOT_TIME",
    3: "NEW_TIME",
    4: "OLD_TIME",
    5: "INIT_PROCESS",
    6: "LOGIN_PROCESS",
    7: "USER_PROCESS",
    8: "DEAD_PROCESS",
    9: "ACCOUNTING",
}


def decode_str(raw: bytes) -> str:
    return raw.split(b"\x00", 1)[0].decode("utf-8", errors="replace")


def parse_wtmp(path: str) -> None:
    with open(path, "rb") as f:
        while chunk := f.read(RECORD_SIZE):
            if len(chunk) < RECORD_SIZE:
                break
            fields = struct.unpack(RECORD_FORMAT, chunk)
            ut_type = fields[0]
            ut_pid = fields[1]
            ut_line = decode_str(fields[2])
            ut_id = decode_str(fields[3])
            ut_user = decode_str(fields[4])
            ut_host = decode_str(fields[5])
            tv_sec = fields[9]
            ts = datetime.datetime.fromtimestamp(tv_sec, tz=datetime.timezone.utc).strftime(
                "%Y-%m-%d %H:%M:%S UTC"
            )
            type_name = RECORD_TYPES.get(ut_type, f"UNKNOWN({ut_type})")
            print(
                f"[{ts}] type={type_name:<13} pid={ut_pid:<6} "
                f"line={ut_line:<8} id={ut_id:<4} user={ut_user:<14} host={ut_host}"
            )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path_to_wtmp>")
        sys.exit(1)
    parse_wtmp(sys.argv[1])
