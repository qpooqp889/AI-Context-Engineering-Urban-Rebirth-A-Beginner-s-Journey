"""
檔案說明：
更新與合併上下文
目的：學會合併不同 Session 與長期 Context
修仙比喻：靈氣融合 → 修為精進
"""

# 模擬兩個上下文
context_a = [{"標題": "心法A", "內容": "靈氣聚丹田"}]
context_b = [{"標題": "心法B", "內容": "火焰能量運行"}]

# 合併上下文
merged_context = context_a + context_b
print("合併後的上下文:")
for c in merged_context:
    print(f"{c['標題']}: {c['內容']}")

# 模擬更新
merged_context.append({"標題": "心法C", "內容": "雷電之力加持"})
print("\n更新後上下文:")
for c in merged_context:
    print(f"{c['標題']}: {c['內容']}")
