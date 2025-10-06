"""
檔名：ai_journal_export.py
功能：彙整所有心得，輸出成修煉總卷。
"""

with open("mind_journal.txt", "r", encoding="utf-8") as f:
    notes = f.readlines()

summary = f"=== 陳凡修煉總結 ===\n共 {len(notes)} 條心得紀錄\n"
with open("summary_scroll.txt", "w", encoding="utf-8") as s:
    s.write(summary + "".join(notes))

print("📜 修煉卷軸已成，靈光閃耀。")
