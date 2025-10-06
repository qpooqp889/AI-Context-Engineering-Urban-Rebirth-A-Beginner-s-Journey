"""
檔案說明：
結合 Prompt 與 Context，完整小示範
目的：練習如何將 Prompt 與上下文結合，獲得更精準回應
修仙比喻：佈陣完整符文 → 精準施法
"""

# 模擬上下文
context = [
    "昨日練習基本心法，功力微增。",
    "今日想挑戰新的心法。"
]

prompt = "請依照以上修煉進度，給我建議。"
ai_response = "大師，依照您的進度，今日可嘗試結合呼吸與靈氣引導的新心法，效果會更佳。"

print("上下文:", context)
print("Prompt:", prompt)
print("AI 回應:", ai_response)
