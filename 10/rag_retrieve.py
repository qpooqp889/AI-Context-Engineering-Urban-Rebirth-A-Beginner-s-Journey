"""
檔案說明：
建立簡易 RAG 流程：檢索 → 整理回答。
目的：結合檢索與生成的概念。
修仙比喻：喚醒靈氣 → 凝聚法力。
"""

query = "什麼是 RAG？"
retrieved = "RAG 是一種讓 AI 從外部知識檢索資訊的技術。"
generated_answer = f"根據靈氣殘響，得知：{retrieved} 它能讓 AI 更加博學。"

print("使用者提問：", query)
print("AI 回應：", generated_answer)
