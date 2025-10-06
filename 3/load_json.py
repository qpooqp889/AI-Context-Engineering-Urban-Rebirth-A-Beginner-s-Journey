"""
檔案說明：
載入 JSON 格式資料
目的：了解結構化資料的讀取方式
修仙比喻：結晶靈氣 → 體內運行規律化
"""

import json

# 模擬 JSON 資料
json_data = '{"名稱": "陳凡", "修為": "入門境", "法寶": ["靈氣手環", "丹火"]}'
data = json.loads(json_data)

print("載入 JSON 資料:")
for key, value in data.items():
    print(f"{key}: {value}")
