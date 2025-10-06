"""
檔案說明：
整合 Context 與 RAG 模組為智慧分身。
目的：建立能自動回應與檢索的簡單 AI Agent。
修仙比喻：分身合體，靈識化形。
"""

from context_rag_module import retrieve_knowledge
from context_core_module import ContextCore

class ContextAgent:
    def __init__(self):
        self.ctx = ContextCore()

    def reply(self, user_input):
        self.ctx.add_message("user", user_input)
        knowledge = retrieve_knowledge(user_input)
        response = f"AI 分身回應：{knowledge}"
        self.ctx.add_message("ai", response)
        return response

# 模擬使用
agent = ContextAgent()
print(agent.reply("請問什麼是修仙？"))
print("🪶 分身出現，靈識自動回應。")
