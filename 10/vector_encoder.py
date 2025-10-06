"""
檔案說明：
將文字轉換為向量（Embedding），模擬語意能量化。
目的：讓 AI 能理解文字間的語意關聯。
修仙比喻：提煉靈氣 → 轉化為純能量形態。
"""

# 模擬向量化（假設用長度作為能量強度）
documents = [
    "靈氣是一種存在於天地之間的能量。",
    "修士吸收靈氣以增強自身修為。",
    "RAG 是一種讓 AI 從外部知識檢索資訊的技術。",
    "Context Engineering 能讓 AI 理解上下文並持續學習。"
]

embeddings = [len(doc) for doc in documents]  # 模擬向量長度

for i, e in enumerate(embeddings):
    print(f"🔹 第 {i+1} 條文字向量能量值：{e}")
