"""
檔案說明：
模擬多次錯誤與恢復過程
目的：測試系統穩定性與恢復能力
修仙比喻：連續渡劫，測試心法是否穩固

操作結果示意（隨機）：

第 8 章完成重點：

學會穩定思維（try / except）

設計回退策略（Fallback）

建立修煉紀錄（Log）

自覺異常（Self-check）

穩定心法測試（Stability Test）
"""

import random

def practice_cycle():
    if random.random() < 0.3:
        raise Exception("靈氣波動過大！")
    return "靈氣流暢無礙。"

for i in range(5):
    try:
        print(f"第 {i+1} 次修煉：", practice_cycle())
    except Exception as e:
        print(f"⚡ 第 {i+1} 次修煉失敗：{e}")
        print("🌀 啟動回復心法，重新調整。")
