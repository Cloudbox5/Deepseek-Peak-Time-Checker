import time
deepseek_peak_time_utc = {1,2,3,6,7,8,9}
def deepseek_peak_time():
    return time.gmtime().tm_hour in deepseek_peak_time_utc

if __name__ == "__main__":
    print(f"Deepseek Peak Time Checker\n{deepseek_peak_time()}")
    time.sleep(1)
