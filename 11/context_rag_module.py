"""
檔案說明：
建立 RAG（知識檢索）模組。
目的：從小型知識庫搜尋資料以輔助回答。
修仙比喻：搜尋天地靈脈，吸納古籍真靈。
"""

knowledge_base = {
    "修仙": "修仙是指透過不斷修煉提升心靈與力量的過程。",
    "Context Engineering": "Context Engineering 是設計 AI 對話脈絡的技術。"
}

def retrieve_knowledge(query):
    for key, value in knowledge_base.items():
        if key in query:
            return f"🔍 找到知識：{value}"
    return "😕 沒有找到相關知識。"

# 模擬查詢
question = "什麼是 Context Engineering？"
print(retrieve_knowledge(question))
print("🌬️ 靈脈運行，古籍之氣流入丹田。")
