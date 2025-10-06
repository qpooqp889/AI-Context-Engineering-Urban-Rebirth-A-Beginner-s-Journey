"""
檔案說明：
載入文字資料或古籍內容，準備轉換為向量。
目的：建立知識來源，讓 AI 有資料可學習。
修仙比喻：收集天地靈氣原石，為煉丹做準備。
"""

# 模擬載入資料
documents = [
    "靈氣是一種存在於天地之間的能量。",
    "修士吸收靈氣以增強自身修為。",
    "RAG 是一種讓 AI 從外部知識檢索資訊的技術。",
    "Context Engineering 能讓 AI 理解上下文並持續學習。"
]

print("📜 成功載入資料，共", len(documents), "條。")
for doc in documents:
    print("-", doc)
