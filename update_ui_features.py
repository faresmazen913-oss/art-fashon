with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

# 1. تحديث نسبة شريط الوقت لـ 120 ثانية
h = h.replace("(st.time_left/90)*100", "(st.time_left/120)*100")

# 2. إضافة زرار تغيير الكلمة للرسام وزرار الاستسلام للجميع
old_clear = '<button class="tool-btn" style="background:#e84118" onclick="instantClear()">مسح 🗑️</button>'
new_tools = '''<button id="reroll-btn" class="tool-btn" style="background:#9c88ff; color:#000;" onclick="rerollWord()">تغيير الكلمة 🔄</button>
      <button class="tool-btn" style="background:#e84118" onclick="instantClear()">مسح 🗑️</button>'''
h = h.replace(old_clear, new_tools)

old_chat = '<div id="chat"></div>'
new_chat = '''<div style="margin-bottom:5px;">
    <button id="surrender-btn" class="tool-btn" style="background:#7f8fa6; width:100%; font-size:13px;" onclick="voteSurrender()">🏳️ استسلام (يتطلب موافقة الكل)</button>
  </div>
  <div id="chat"></div>'''
h = h.replace(old_chat, new_chat)

# 3. تحديث منطق الأزرار في syncState وإضافة دوال rerollWord و voteSurrender
old_sync_end = 'const ch=document.getElementById("chat");'
new_sync_logic = '''const rb = document.getElementById("reroll-btn");
      if(rb){
        const used = (st.used_reroll || []).includes(myName);
        rb.disabled = used;
        rb.style.opacity = used ? "0.4" : "1";
        rb.innerText = used ? "تم التغيير 🚫" : "تغيير الكلمة 🔄";
      }
      const sb_btn = document.getElementById("surrender-btn");
      if(sb_btn && st.drawer){
        const votes = st.surrender_votes || [];
        const total = Object.keys(st.players).length;
        if(votes.includes(myName)){
          sb_btn.innerText = `⏳ في انتظار موافقة الباقي (${votes.length}/${total})...`;
          sb_btn.style.background = "#e1b12c"; sb_btn.style.color = "#000";
        } else if(votes.length > 0){
          sb_btn.innerText = `✅ اضغط للموافقة على الاستسلام (${votes.length}/${total})`;
          sb_btn.style.background = "#4cd137"; sb_btn.style.color = "#000";
        } else {
          sb_btn.innerText = "🏳️ استسلام (يتطلب موافقة الكل)";
          sb_btn.style.background = "#7f8fa6"; sb_btn.style.color = "#fff";
        }
      }
      const ch=document.getElementById("chat");'''

h = h.replace(old_sync_end, new_sync_logic)

old_restart_fn = 'async function restartGame()'
new_fns = '''async function rerollWord(){ await fetch(`${baseUrl}/reroll`,{method:"POST",body:JSON.stringify({name:myName})}); }
  async function voteSurrender(){ await fetch(`${baseUrl}/surrender`,{method:"POST",body:JSON.stringify({name:myName})}); }
  async function restartGame()'''

h = h.replace(old_restart_fn, new_fns)

with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم تحديث الواجهة بكل الأزرار والمميزات بنجاح!")
