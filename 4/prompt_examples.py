"""
檔案說明：
提供 Prompt 範例示範
目的：理解 Examples 如何幫助 AI 學習回答
修仙比喻：法陣演示 → 模擬靈氣運行
"""

# 模擬 Prompt 範例
examples = [
    {"問題": "什麼是 AI？", "回答": "AI 是人工智慧，可以協助人類完成任務。"},
    {"問題": "什麼是 LLM？", "回答": "LLM 是大型語言模型，用於理解與生成文字。"}
]

# 模擬 AI 回應
new_question = "什麼是 Context Engineering？"
ai_response = "Context Engineering 是設計上下文，使 AI 回應更精準的技巧。"

print("Prompt 範例:")
for ex in examples:
    print(f"問題: {ex['問題']} -> 回答: {ex['回答']}")

print("\n新問題:", new_question)
print("AI 回應:", ai_response)
