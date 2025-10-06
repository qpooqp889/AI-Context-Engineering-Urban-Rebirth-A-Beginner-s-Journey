"""
檔案功能：安裝 Python 套件、建立虛擬環境
修仙比喻：鍛造法器，準備修煉場地
"""

import os
import subprocess
import sys

# ---------------------------
# 1. 建立虛擬環境
# ---------------------------
venv_dir = "venv"
if not os.path.exists(venv_dir):
    subprocess.run([sys.executable, "-m", "venv", venv_dir])
    print(f"虛擬環境 '{venv_dir}' 已建立，法器已鍛造完成。")
else:
    print(f"虛擬環境 '{venv_dir}' 已存在，法器已備齊。")

# ---------------------------
# 2. 啟動虛擬環境並安裝套件
# ---------------------------
# 注意：在 Python 程式內直接啟動 venv 不會影響目前 Python 執行環境，
# 所以通常在終端使用：
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
# 然後安裝套件：
packages = ["python-dotenv"]
print("開始安裝套件：", packages)
subprocess.run([sys.executable, "-m", "pip", "install"] + packages)

print("""
操作結果示意：
1️⃣ 建立虛擬環境 venv
2️⃣ 安裝套件 python-dotenv
修仙比喻：法器已備齊，陳凡可以開始吸取天地靈氣，準備修煉！
""")
