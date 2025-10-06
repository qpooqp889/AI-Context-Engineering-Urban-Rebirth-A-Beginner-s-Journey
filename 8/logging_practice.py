"""
檔案說明：
建立 Log 紀錄錯誤與修煉過程
目的：追蹤靈氣流動狀態，方便未來回顧
修仙比喻：以靈符記錄修煉軌跡
"""

import datetime

def write_log(message):
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.datetime.now()}] {message}\n")

try:
    print("進行靈氣聚集……")
    energy = 100 / 0
except Exception as e:
    print("⚠️ 靈氣錯亂，記錄於靈符。")
    write_log(f"錯誤發生：{e}")
finally:
    print("修煉紀錄已完成。")
