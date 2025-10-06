"""
檔案說明：
模擬短期上下文保存
目的：理解 Session 內 Context 的作用
修仙比喻：丹田靈氣循環 → 臨時記憶
"""

# 模擬對話上下文
session = []

def add_message(role, message):
    session.append({"角色": role, "訊息": message})
    print(f"{role}: {message}")

# 模擬對話
add_message("使用者", "嗨，AI！")
add_message("AI", "大師您好！今天想練哪一門心法？")
add_message("使用者", "教我一個簡單心法。")
add_message("AI", "集中靈力，想像能量在體內流動。")

# 查看 Session 內容
print("\n短期上下文:")
for msg in session:
    print(f"{msg['角色']}: {msg['訊息']}")
