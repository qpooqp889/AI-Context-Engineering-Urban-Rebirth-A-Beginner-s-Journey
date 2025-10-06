"""
檔案說明：
載入 CSV 格式資料
目的：理解表格資料的讀取方法
修仙比喻：集中靈氣 → 按序分配功力
"""

import csv
from io import StringIO

# 模擬 CSV 資料
csv_data = """名稱,修為,法寶
陳凡,入門境,靈氣手環
李清,築基境,丹火
"""

f = StringIO(csv_data)
reader = csv.DictReader(f)

print("載入 CSV 資料:")
for row in reader:
    print(row)
