"""
檔案說明：
進行 Context AI 系統整合測試。
目的：模擬實際互動，檢查所有模組協作是否正常。
修仙比喻：丹成試火，驗證靈氣流通無礙。
"""

from context_agent_integration import ContextAgent

agent = ContextAgent()

test_inputs = [
    "你好！",
    "什麼是修仙？",
    "那 Context Engineering 呢？"
]

print("🚀 測試開始")
for msg in test_inputs:
    print("👤 使用者：", msg)
    print("🤖", agent.reply(msg))
print("✅ 系統整合測試完成！")
print("🌟 丹成出爐，靈氣環流無礙。")


