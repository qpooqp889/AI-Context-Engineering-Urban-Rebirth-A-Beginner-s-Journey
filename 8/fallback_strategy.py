"""
檔案說明：
設計回退策略（Fallback）
目的：在主要方法失敗時自動切換備用方案
修仙比喻：法術失靈時，換用次級法穩定靈氣
"""

def main_spell():
    raise Exception("主法失靈，靈氣不穩！")

def backup_spell():
    return "次級法啟動，靈氣重新流動。"

try:
    result = main_spell()
except Exception as e:
    print("❌", e)
    result = backup_spell()

print("✨ 修煉結果：", result)
