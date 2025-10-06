"""
檔案說明：
初始化 AI Context 專案結構與環境設定。
目的：建立專案根目錄、設定檔、確認環境。
修仙比喻：開壇立道場，布下靈氣結界。
"""

import os
import json

# 建立專案資料夾
os.makedirs("context_ai_project", exist_ok=True)

# 建立設定檔
config = {
    "project_name": "Urban Rebirth AI",
    "version": "1.0",
    "modules": ["context_core", "rag_module", "agent_core"]
}

with open("context_ai_project/config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

print("✅ 專案初始化完成！")
print("📂 建立資料夾：context_ai_project/")
print("⚙️ 生成設定檔：config.json")

# 修仙比喻
print("🌌 靈氣穩定，修煉道場已立。")
