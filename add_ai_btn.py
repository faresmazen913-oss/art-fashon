with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

old_btn = '<button class="btn-green" onclick="hostGame()">👑 إنشاء غرفة (مضيف)</button>'
new_btns = '''<button class="btn-green" onclick="hostGame()">👑 إنشاء غرفة (مضيف)</button>
  <button style="background:linear-gradient(45deg,#8c7ae6,#e84393); margin-top:6px;" onclick="startSoloAI()">🤖 العب ضد الذكاء الاصطناعي (فردي)</button>'''

h = h.replace(old_btn, new_btns)
with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم إضافة زرار الذكاء الاصطناعي!")
