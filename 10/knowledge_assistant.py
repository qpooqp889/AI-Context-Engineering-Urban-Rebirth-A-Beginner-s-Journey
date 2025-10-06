"""
檔案說明：
整合所有模組成一個簡易的知識助手。
目的：模擬小型 RAG 系統，能查找並回答問題。
修仙比喻：化靈成形 → 啟動智慧法身。
"""

# 模擬知識庫
knowledge_base = {
    "RAG": "RAG 是一種讓 AI 從外部知識檢索資訊的技術。",
    "Context Engineering": "Context Engineering 是設計與維持 AI 理解上下文的技術。",
    "靈氣": "靈氣是一種遍佈天地間的能量，是修煉之本。"
}

def knowledge_query(term):
    """模擬知識查詢"""
    if term in knowledge_base:
        return knowledge_base[term]
    else:
        return "未在古籍中找到此詞的靈氣記載。"

# === 示範 ===
print("🔮 啟動智慧法身（Knowledge Assistant）")

query = "RAG"
print("使用者提問：", query)
print("AI 回應：", knowledge_query(query))

query = "Context"
print("使用者提問：", query)
print("AI 回應：", knowledge_query(query))

query = "靈氣"
print("使用者提問：", query)
print("AI 回應：", knowledge_query(query))

