"""
檔案說明：
建立可重用與擴展 Agent
目的：讓 Agent 可多次使用與擴展任務
修仙比喻：分身技能可複製 → 靈氣分身靈活運用

涵蓋 基本 Agent 架構、工具整合、任務設定、對話管理、可重用性，並搭配修仙比喻，非常適合初學者練習 AI Agent 設計。
"""

# 模擬可重用 Agent
def reusable_agent(task):
    return f"分身處理 '{task}' → 任務完成！"

tasks = ["心法練習", "靈氣符文整理", "查詢靈氣法典"]
for t in tasks:
    print(reusable_agent(t))
