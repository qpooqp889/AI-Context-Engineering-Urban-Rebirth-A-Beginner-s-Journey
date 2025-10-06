"""
檔案說明：
建立基本 Agent 架構
目的：理解 Input → Process → Output 流程
修仙比喻：靈氣分身行動 → 接收指令、執行施法、回報結果
"""

# 模擬 Agent
def agent_action(user_input):
    response = f"分身回應: 收到 '{user_input}'，開始施法。"
    return response

# 測試 Agent
user_input = "教我新心法"
ai_response = agent_action(user_input)

print("使用者:", user_input)
print("Agent:", ai_response)
