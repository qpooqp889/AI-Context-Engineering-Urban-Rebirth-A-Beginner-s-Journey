
## 安裝 Python 虛擬環境說明

1. 安裝 Python（建議 3.8 以上版本）。
2. 開啟命令提示字元（cmd），切換到本專案資料夾。
3. 建立虛擬環境：
	```cmd
	python -m venv venv
	```
4. 啟動虛擬環境：
	```cmd
	venv\Scripts\activate
	```
5. 安裝所需套件：
	```cmd
	pip install -r requirements.txt
	```

	## 專案目錄結構說明

	此專案包含多個章節範例與實作檔案，用於學習如何建立與整合 AI 上下文工程相關功能。主要目錄說明（最上層為專案根目錄）：

	- `1/` ~ `12/`：章節或主題目錄，每個資料夾內含示範程式（例如 `agent_demo.py`, `context_core_module.py` 等）。
	- `requirements.txt`：第三方 Python 套件清單，使用 `pip install -r requirements.txt` 安裝。
	- `README.MD`：專案說明與環境設定教學。

	範例工作流程：
	1. 建立並啟動虛擬環境（Windows 或 macOS/Linux）。
	2. 安裝 `requirements.txt` 中列出的套件。
	3. 查看欲執行的範例檔案（例如 `1/agent_demo.py`），並依註解填入任何必要的 API 金鑰或環境變數（可使用 `.env` 檔和 `python-dotenv`）。

	若你要搜尋專案中使用了哪些第三方套件，可以在專案資料夾下執行（Windows cmd）：

	```cmd
	findstr /R /C:"^import " /C:"^from " /S *.py
	```

	（macOS / Linux 可用：

	```bash
	grep -R "^import \|^from " .
	```

	）

	## 在 Windows 上安裝 Python 與設定虛擬環境（繁體中文）

	1. 下載並安裝 Python：請至 https://www.python.org/downloads/ 下載適用版本（建議 3.8 以上）。在安裝畫面勾選「Add Python to PATH」。
	2. 開啟命令提示字元（cmd），切換到本專案資料夾：

	```cmd
	cd "C:\Users\你\Documents\python\AI Context Engineering Urban Rebirth – A Beginner’s Journey"
	```

	3. 建立虛擬環境：

	```cmd
	python -m venv venv
	```

	4. 啟動虛擬環境：

	```cmd
	venv\Scripts\activate
	```

	5. 安裝套件：

	```cmd
	pip install -r requirements.txt
	```

	6. 若需設定環境變數（例如 API_KEY），請建立 `.env` 檔並加入 `KEY=value`，程式中可用 `python-dotenv` 載入。

	## 在 macOS / Linux 上安裝 Python 與設定虛擬環境（繁體中文）

	1. macOS 建議使用 Homebrew 或官方安裝程式安裝 Python：

	```bash
	# 使用 Homebrew
	brew install python
	```

	2. 在終端機切換到專案資料夾：

	```bash
	cd "/Users/你/Documents/python/AI Context Engineering Urban Rebirth – A Beginner’s Journey"
	```

	3. 建立虛擬環境：

	```bash
	python3 -m venv venv
	```

	4. 啟動虛擬環境：

	```bash
	source venv/bin/activate
	```

	5. 安裝套件：

	```bash
	pip install -r requirements.txt
	```

	## 關於 requirements.txt

	目前自動掃描專案後偵測到的第三方套件：

	```
	python-dotenv
	```

	如果你的範例需要其他第三方套件（例如 `openai`, `langchain`, `requests` 等），請手動將它們加入 `requirements.txt`，並建議 pin 版本以確保可重現性，例如：

	```
	openai==1.0.0
	langchain==0.0.1
	```

	若要鎖定目前環境中的確切版本，可在已啟動虛擬環境後執行：

	```cmd
	pip freeze > requirements.txt
	```

	---

	如需我幫你：
	- 檢查專案哪些檔案使用了某個第三方套件並把它加入 `requirements.txt`。
	- 將 `requirements.txt` pin 版本或產生 `pip freeze` 的建議內容。
	請告訴我你要我做哪一項。

---

## Python Virtual Environment Setup Instructions

1. Install Python (recommended version 3.8 or above).
2. Open Command Prompt (cmd) and navigate to the project folder.
3. Create a virtual environment:
	```cmd
	python -m venv venv
	```
4. Activate the virtual environment:
	```cmd
	venv\Scripts\activate
	```
5. Install required packages:
	```cmd
	pip install -r requirements.txt
	```
