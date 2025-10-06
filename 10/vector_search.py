"""
檔案說明：
在向量空間中搜尋最相似的內容。
目的：模擬語意相似度搜尋。
修仙比喻：探測靈脈流向，尋找最契合的靈氣源。
"""

query = "什麼是 RAG？"
documents = [
    "靈氣是一種存在於天地之間的能量。",
    "修士吸收靈氣以增強自身修為。",
    "RAG 是一種讓 AI 從外部知識檢索資訊的技術。",
    "Context Engineering 能讓 AI 理解上下文並持續學習。"
]

# 模擬搜尋（用關鍵字簡單匹配）
results = [doc for doc in documents if "RAG" in doc]

print("🔍 查詢內容：", query)
print("✨ 搜尋結果：")
for r in results:
    print("-", r)
