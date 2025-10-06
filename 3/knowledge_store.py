"""
檔案說明：
建立小型知識庫
目的：模擬知識注入與儲存
修仙比喻：丹田構建內功 → 儲存天地精華
"""

# 模擬知識庫
knowledge_base = []

def add_knowledge(title, content):
    knowledge_base.append({"標題": title, "內容": content})
    print(f"已注入知識：{title}")

# 注入資料
add_knowledge("修煉心法", "集中靈氣，感受丹田運行。")
add_knowledge("法寶使用", "靈氣手環可增幅內功。")

print("\n知識庫內容:")
for k in knowledge_base:
    print(f"{k['標題']}: {k['內容']}")
