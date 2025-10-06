"""
檔案說明：
進行簡單查詢測試
目的：模擬知識庫查詢功能
修仙比喻：善用內功 → 精準提取靈氣力量
"""

# 模擬知識庫
knowledge_base = [
    {"標題": "修煉心法", "內容": "集中靈氣，感受丹田運行。"},
    {"標題": "法寶使用", "內容": "靈氣手環可增幅內功。"}
]

# 模擬查詢
query = "心法"
results = [k for k in knowledge_base if query in k["標題"] or query in k["內容"]]

print(f"查詢關鍵字: {query}")
print("查詢結果:")
for r in results:
    print(f"{r['標題']}: {r['內容']}")
