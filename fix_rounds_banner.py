# 1. إصلاح حفظ عدد الجولات في server.py
with open("server.py", "r", encoding="utf-8") as f:
    s = f.read()

old_host = 'if data.get("is_host"):'
new_host = '''if data.get("is_host"):
                if data.get("max_rounds"):
                    state["max_rounds"] = int(data["max_rounds"])'''
s = s.replace(old_host, new_host)

with open("server.py", "w", encoding="utf-8") as f:
    f.write(s)

# 2. إضافة بانر الاحتفال في نص الشاشة في www/index.html
with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

banner_html = '''<canvas id="confetti"></canvas>
<div id="win-banner" class="hidden" style="position:fixed; top:40%; left:50%; transform:translate(-50%,-50%); background:linear-gradient(45deg,#f7971e,#ffd200); color:#090d16; padding:20px 25px; border-radius:20px; font-size:22px; font-weight:900; z-index:10001; box-shadow:0 10px 30px rgba(0,0,0,0.7); border:4px solid #fff; width:85%; max-width:360px; text-align:center;"></div>'''

h = h.replace('<canvas id="confetti"></canvas>', banner_html)

old_win_js = 'if(st.messages[st.messages.length-1].includes("جابها صح")){launchConfetti();playWinSound();}'
new_win_js = '''const lastM = st.messages[st.messages.length-1];
        if(lastM.includes("جابها صح")){
          launchConfetti(); playWinSound();
          const winnerName = lastM.split(" ")[1];
          const wb = document.getElementById("win-banner");
          wb.innerHTML = `🎉 ألف مبروك يا ${winnerName}! 🎉<br><span style="font-size:26px; color:#c23616;">+100 نقطة 🏆</span>`;
          wb.classList.remove("hidden");
          setTimeout(() => wb.classList.add("hidden"), 3000);
        }'''

h = h.replace(old_win_js, new_win_js)

with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)

print("✅ تم إصلاح عدد الجولات وإضافة بانر الاحتفال في نص الشاشة!")
