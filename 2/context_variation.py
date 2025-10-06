"""
檔案說明：
嘗試不同 Context，觀察 AI 回應差異
目的：理解上下文如何影響 AI 回應
修仙比喻：調整靈氣流 → 試煉感知能力
"""

# 模擬不同上下文
contexts = [
    "今天心情愉快，想練習輕鬆心法。",
    "今天很累，只想快速提升功力。",
]

for ctx in contexts:
    ai_response = f"大師，依照您的狀態：'{ctx}'，建議使用相應心法修煉。"
    print("上下文:", ctx)
    print("AI 回應:", ai_response)
    print("---")
