with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

old_colors = h[h.find('<div class="colors">'):h.find('</div>\n    <div class="tools-row">')+6]
new_colors = """<div class="colors">
      <div class="color selected" style="background:#000000" onclick="setColor('#000000',this)"></div>
      <div class="color" style="background:#7f8fa6" onclick="setColor('#7f8fa6',this)"></div>
      <div class="color" style="background:#ffffff" onclick="setColor('#ffffff',this)"></div>
      <div class="color" style="background:#e84118" onclick="setColor('#e84118',this)"></div>
      <div class="color" style="background:#c23616" onclick="setColor('#c23616',this)"></div>
      <div class="color" style="background:#fa8231" onclick="setColor('#fa8231',this)"></div>
      <div class="color" style="background:#fbc531" onclick="setColor('#fbc531',this)"></div>
      <div class="color" style="background:#4cd137" onclick="setColor('#4cd137',this)"></div>
      <div class="color" style="background:#009432" onclick="setColor('#009432',this)"></div>
      <div class="color" style="background:#00a8ff" onclick="setColor('#00a8ff',this)"></div>
      <div class="color" style="background:#192a56" onclick="setColor('#192a56',this)"></div>
      <div class="color" style="background:#8c7ae6" onclick="setColor('#8c7ae6',this)"></div>
      <div class="color" style="background:#e84393" onclick="setColor('#e84393',this)"></div>
      <div class="color" style="background:#ffcccc" onclick="setColor('#ffcccc',this)" title="لون البشرة"></div>
      <div class="color" style="background:#795548" onclick="setColor('#795548',this)"></div>
      <input type="color" value="#ff0055" onchange="setColor(this.value, this)" style="width:26px; height:26px; padding:0; border:2px solid #fbc531; border-radius:50%; cursor:pointer;" title="اختار أي لون">
    </div>"""

h = h.replace(old_colors, new_colors)
with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم إضافة 16 لون + عجلة اختيار أي لون!")
