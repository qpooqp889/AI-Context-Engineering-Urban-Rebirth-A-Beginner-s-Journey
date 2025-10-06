"""
檔案說明：
示範 try / except 錯誤捕捉
目的：學習在 AI 或程式出錯時保持穩定
修仙比喻：靈氣暴走時，穩住心神以免走火入魔
"""

try:
    print("開始吸收靈氣……")
    result = 10 / 0   # 故意製造錯誤
    print("修煉結果：", result)
except ZeroDivisionError:
    print("⚡ 發現靈氣暴衝！啟動防護心法……")
finally:
    print("修煉結束，心境平穩。")
