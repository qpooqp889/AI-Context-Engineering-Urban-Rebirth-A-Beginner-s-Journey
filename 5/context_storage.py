"""
檔案說明：
儲存與載入 Context
目的：理解如何持久化上下文資料
修仙比喻：將靈氣封印 → 可隨時提取
"""

# 模擬儲存與載入 Context
context_storage = []

def save_context(title, content):
    context_storage.append({"標題": title, "內容": content})
    print(f"已封印靈氣：{title}")

def load_context():
    print("\n載入靈氣封印內容:")
    for c in context_storage:
        print(f"{c['標題']}: {c['內容']}")

# 模擬操作
save_context("呼吸心法", "專注呼吸，靈氣流暢。")
save_context("火焰心法", "掌心引導火焰能量。")
load_context()
