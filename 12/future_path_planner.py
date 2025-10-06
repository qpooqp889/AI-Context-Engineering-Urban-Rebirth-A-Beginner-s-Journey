"""
檔名：future_path_planner.py
功能：生成個人未來修煉方向建議。
"""

import random

paths = [
    "精修 RAG 與向量記憶",
    "鍛造多 Agent 協作系統",
    "探索多模態修仙：語音、圖像、文字一體"
]

print("🔮 你的修仙方向建議：")
for p in random.sample(paths, 3):
    print("👉", p)
