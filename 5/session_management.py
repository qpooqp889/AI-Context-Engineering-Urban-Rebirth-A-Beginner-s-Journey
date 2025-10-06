"""
檔案說明：
管理多個 Session
目的：學會同時處理多個對話 Session
修仙比喻：法陣維持 → 控制靈氣流動
"""

# 模擬多個 Session
sessions = {
    "Session1": [],
    "Session2": []
}

def add_to_session(session_name, role, message):
    sessions[session_name].append({"角色": role, "訊息": message})
    print(f"[{session_name}] {role}: {message}")

# 模擬對話
add_to_session("Session1", "使用者", "練習呼吸心法")
add_to_session("Session1", "AI", "集中丹田，感受靈氣")
add_to_session("Session2", "使用者", "練習火焰心法")
add_to_session("Session2", "AI", "火焰能量在掌心環繞")

print("\n各 Session 狀態:")
for s_name, msgs in sessions.items():
    print(f"{s_name}:")
    for m in msgs:
        print(f"  {m['角色']}: {m['訊息']}")
