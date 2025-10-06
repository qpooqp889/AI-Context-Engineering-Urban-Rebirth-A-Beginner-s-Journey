"""
檔案說明：
可重用 Prompt 範例設計
目的：練習設計可以多次使用的 Prompt
修仙比喻：符文通用 → 不同場景皆可使用
"""

# 模擬可重用 Prompt
reusable_prompt = {
    "System": "你是一個博學的 AI 助手，回答問題保持簡潔清楚。",
    "Examples": [
        {"問題": "什麼是 AI？", "回答": "人工智慧可以協助人類完成各種任務。"}
    ]
}

# 模擬使用場景
user_inputs = ["解釋 LLM", "什麼是 Context Engineering？"]
for u in user_inputs:
    ai_response = f"大師，根據提示，'{u}' 的回答是 AI 將上下文處理後給出的精準回應。"
    print("使用者:", u)
    print("AI 回應:", ai_response)
    print("---")
