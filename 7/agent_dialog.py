"""
檔案說明：
管理對話 Session 與 Context
目的：理解 Agent 如何保持上下文
修仙比喻：分身記憶過往修煉 → 精準回應
"""

# 模擬 Session
session_context = []

def agent_dialog(user_input):
    session_context.append(user_input)
    response = f"分身回應: 已記住 '{user_input}'，提供建議施法。"
    return response

# 測試對話
user_inputs = ["練新心法", "需要查閱靈氣典籍"]
for u in user_inputs:
    print(agent_dialog(u))

print("\n目前 Session 上下文:", session_context)
