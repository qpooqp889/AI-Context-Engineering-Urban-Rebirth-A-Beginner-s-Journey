"""
檔案說明：
建立 Context 核心模組，保存上下文記憶。
目的：能追蹤多輪對話，維持語意連貫。
修仙比喻：聚靈為丹，運氣歸一。
"""

class ContextCore:
    def __init__(self):
        self.memory = []

    def add_message(self, role, content):
        self.memory.append({"role": role, "content": content})

    def summarize(self):
        return " | ".join([m["content"] for m in self.memory[-3:]])

# 模擬互動
ctx = ContextCore()
ctx.add_message("user", "你好！")
ctx.add_message("ai", "你好，我是你的修煉助手。")
ctx.add_message("user", "幫我記住這次對話。")

print("🧠 對話摘要：", ctx.summarize())
print("✨ 靈氣循環流暢，記憶不散。")
