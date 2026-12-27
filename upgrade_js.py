with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

# 1. متغير كتم الصوت
h = h.replace("let lastTickSec = -1;", "let lastTickSec = -1, isMuted = false;")
h = h.replace("if (audioCtx.state === \"suspended\")", "if (isMuted) return;\n      if (audioCtx.state === \"suspended\")")

# 2. إرسال عدد الجولات عند الاتصال
h = h.replace('category:document.getElementById("category").value,is_host:isHost,pin:pin',
              'category:document.getElementById("category").value,max_rounds:document.getElementById("rounds-select").value,is_host:isHost,pin:pin')

# 3. عرض التلميح للمخمنين
old_guess_status = 'else{sb.innerText=`👀 ${st.drawer} يرسم... خمن (+100)`;'
new_guess_status = 'else{sb.innerText=`👀 ${st.drawer} يرسم... خمن بسرعة!`; document.getElementById("hint-bar").innerText = st.hint ? `💡 تلميح: ${st.hint}` : "";'
h = h.replace(old_guess_status, new_guess_status)
h = h.replace('else if(isDrawer){sb.innerText=`🖌️ ارسم: [ ${st.word} ]`;',
              'else if(isDrawer){sb.innerText=`🖌️ ارسم: [ ${st.word} ]`; document.getElementById("hint-bar").innerText = st.hint ? `التلميح الظاهر لهم: ${st.hint}` : "";')

# 4. دعم action.type === "bg" في applyAction
h = h.replace('if(a.type==="fill")floodFill(a.x,a.y,a.c);',
              'if(a.type==="bg"){ctx.fillStyle=a.c;ctx.fillRect(0,0,canvas.width,canvas.height);}else if(a.type==="fill")floodFill(a.x,a.y,a.c);')

# 5. إضافة دوال toggleMute, fillBackground, saveDrawing
extra_fns = '''function toggleMute(){ isMuted = !isMuted; document.getElementById("mute-btn").innerText = isMuted ? "🔇" : "🔊"; }
  function fillBackground(){
    actionId++;
    const act = {id: actionId, type: "bg", c: currentColor};
    localActions.push(act); applyAction(act);
    fetch(`${baseUrl}/action`,{method:"POST",body:JSON.stringify({name:myName,action:act})});
  }
  function saveDrawing(){
    const link = document.createElement("a");
    link.download = `ELGEN-ART-${Date.now()}.png`;
    link.href = canvas.toDataURL("image/png");
    link.click();
  }
  async function restartGame()'''

h = h.replace("async function restartGame()", extra_fns)

with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("🎉 مبروك! تم الانتهاء من النسخة الأسطورية الكاملة!")
