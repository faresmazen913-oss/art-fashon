with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

h = h.replace("let lastTickSec=-1, isMuted=false;", "let lastTickSec=-1, isMuted=false, currentRound=0;")

old_round_txt = 'document.getElementById("round-info").innerText=`الجولة ${st.round_num}/${st.max_rounds}`;'
new_round_txt = '''if(st.round_num !== currentRound){
        currentRound = st.round_num;
        localActions = [];
        serverActionCount = 0;
        redrawAll([]);
      }
      document.getElementById("round-info").innerText=`الجولة ${st.round_num}/${st.max_rounds}`;'''

h = h.replace(old_round_txt, new_round_txt)
with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم تفعيل مسح السبورة تلقائياً مع كل جولة جديدة!")
