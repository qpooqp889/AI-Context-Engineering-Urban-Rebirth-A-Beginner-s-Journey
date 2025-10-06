"""
檔案說明：
整合簡單工具或 API
目的：學會讓 Agent 使用外部工具
修仙比喻：法寶輔助分身 → 增強修煉能力
"""

# 模擬工具輔助
def use_tool(tool_name, task):
    return f"使用 {tool_name} 協助完成 '{task}'"

# Agent 行動
task = "查詢靈氣心法資料"
ai_response = use_tool("靈氣典籍 API", task)

print("Agent 任務:", task)
print("Agent 回應:", ai_response)
