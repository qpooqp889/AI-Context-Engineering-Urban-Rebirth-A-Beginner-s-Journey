"""
檔名：mind_reflection.py
功能：記錄每日修煉心得，形成反思日誌。

輸入:
今日修煉所得：理解了Context流動原理。

"""

# 模擬代碼
from datetime import datetime

entry = input("今日修煉所得：")
with open("mind_journal.txt", "a", encoding="utf-8") as f:
    f.write(f"{datetime.now()} - {entry}\n")

print("✨ 修煉心得已記錄，靈氣循環開始。")
