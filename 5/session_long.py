"""
檔案說明：
模擬長期 Context 保存
目的：理解跨 Session 的 Context 保存與累積
修仙比喻：靈脈注入 → 穩定功力累積
"""

# 模擬長期上下文
long_context = []

def add_long_message(role, message):
    long_context.append({"角色": role, "訊息": message})
    print(f"{role}: {message}")

# 模擬多次 Session
add_long_message("使用者", "今天想練新的心法。")
add_long_message("AI", "大師，請專注呼吸與靈氣引導。")
add_long_message("使用者", "好的，我開始練習。")
add_long_message("AI", "能量穩定流動，功力微增。")

print("\n長期上下文累積:")
for msg in long_context:
    print(f"{msg['角色']}: {msg['訊息']}")
