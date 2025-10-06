"""
檔案說明：
模擬短期 Session 上下文
目的：理解 Session 內短期 Context 運作
修仙比喻：丹田循環靈氣 → 臨時記憶
"""

# 模擬短期 Session
session = []

def add_message(role, message):
    session.append({"角色": role, "訊息": message})
    print(f"{role}: {message}")

# 模擬對話
add_message("使用者", "嗨，AI！")
add_message("AI", "大師您好！今天想練哪一門心法？")
add_message("使用者", "教我新心法。")
add_message("AI", "集中靈力，想像能量在體內流動。")

print("\n短期上下文:")
for msg in session:
    print(f"{msg['角色']}: {msg['訊息']}")
