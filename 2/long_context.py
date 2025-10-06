"""
檔案說明：
模擬跨 Session 保存上下文
目的：理解長期 Context 的累積效果
修仙比喻：靈脈注入 → 穩定功力累積
"""

# 模擬長期上下文
long_context = []

def add_long_message(role, message):
    long_context.append({"角色": role, "訊息": message})
    print(f"{role}: {message}")

# 模擬多次 Session
add_long_message("使用者", "今天想學新心法。")
add_long_message("AI", "大師，請專注呼吸與靈氣流動。")
add_long_message("使用者", "好的，我開始練習。")
add_long_message("AI", "感覺到能量穩定流動，功力微增。")

# 查看長期上下文
print("\n長期上下文累積:")
for msg in long_context:
    print(f"{msg['角色']}: {msg['訊息']}")
