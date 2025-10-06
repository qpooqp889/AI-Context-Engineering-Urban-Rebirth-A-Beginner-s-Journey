"""
檔案說明：
範例上下文保存與回傳
目的：模擬對話保持上下文
修仙比喻：記錄靈氣流 → 穩定修煉脈絡
"""

# 模擬上下文（繁體中文）
conversation = []

def add_message(role, message):
    conversation.append({"role": role, "message": message})
    print(f"{role}: {message}")

# 模擬對話
add_message("使用者", "嗨，AI！")
add_message("AI", "大師您好！請問今天想修煉哪一門功法？")
add_message("使用者", "教我一個修煉心法。")
add_message("AI", "集中靈力，想像能量在體內流動，慢慢提升功力。")

# 查看完整上下文
print("\n完整對話上下文：")
for msg in conversation:
    print(f"{msg['role']}: {msg['message']}")
