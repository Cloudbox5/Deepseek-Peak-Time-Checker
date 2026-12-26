import time


PEAK_HOURS_UTC = frozenset({1, 2, 3, 6, 7, 8, 9})


def deepseek_peak_time() -> bool:
    """現在のUTC時刻が混雑時間帯か返す。"""
    return time.gmtime().tm_hour in PEAK_HOURS_UTC


if __name__ == "__main__":
    print(f"Deepseek Peak Time Checker\n{deepseek_peak_time()}")
