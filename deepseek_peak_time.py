from __future__ import annotations

import time

# DeepSeekのピークタイム(UTCの時)。変更されない定数なのでfrozensetで保持
DEEPSEEK_PEAK_HOURS_UTC = frozenset({1, 2, 3, 6, 7, 8, 9})


def deepseek_peak_time(now: time.struct_time | None = None) -> bool:
    """現在(またはnowで指定した時刻)がUTC基準でピークタイムならTrueを返す。"""
    return (now or time.gmtime()).tm_hour in DEEPSEEK_PEAK_HOURS_UTC


if __name__ == "__main__":
    print(f"Deepseek Peak Time Checker\n{deepseek_peak_time()}")
    time.sleep(1)
