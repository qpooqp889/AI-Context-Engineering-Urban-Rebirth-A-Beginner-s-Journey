"""
檔案說明：
加入自我診斷與提示
目的：在程式或 Agent 出錯時給出修正建議
修仙比喻：靈覺覺察氣脈異常，及時調整呼吸法
"""

def self_check(energy_level):
    if energy_level <= 0:
        raise ValueError("靈氣耗盡，需靜坐調息！")
    else:
        return "靈氣運轉正常。"

try:
    print("檢查靈氣流動……")
    status = self_check(0)
    print("狀態：", status)
except ValueError as e:
    print("💡 提示：", e)
    print("建議：進行 5 分鐘冥想，恢復靈氣。")
