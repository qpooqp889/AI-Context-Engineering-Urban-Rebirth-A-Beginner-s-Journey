"""
檔案說明：
建立最簡單 AI Agent 模擬
目的：理解 Agent 可以自動回應任務
修仙比喻：分身試煉 → 靈氣化作助手
"""

# 模擬 Agent 回應（繁體中文）
def simple_agent(task):
    responses = {
        "問候": "大師您好！今天想從哪裡開始修煉呢？",
        "狀態": "所有系統運行正常，靈氣充足。",
        "學習": "我正在吸收新的知識，提升靈力。"
    }
    return responses.get(task, "任務未被識別。")

# 使用 Agent
tasks = ["問候", "狀態", "學習"]
for t in tasks:
    print(f"任務: {t} -> Agent 回應: {simple_agent(t)}")
