with open("www/index.html", "r", encoding="utf-8") as f: h = f.read()

mic_ui = '''<div style="display:flex; gap:5px; margin-bottom:5px;">
    <button id="mic-btn" class="tool-btn" style="background:#0097e6; width:65%; font-size:13px;" ontouchstart="startTalk()" ontouchend="stopTalk()" onmousedown="startTalk()" onmouseup="stopTalk()">🎙️ اضغط باستمرار للتحدث</button>
    <button id="dev-btn" class="tool-btn hidden" style="background:#fbc531; color:#000; width:35%; font-size:12px;" onclick="toggleDevPanel()">👑 تحكم المطور</button>
  </div>
  <div id="dev-panel" class="hidden" style="background:rgba(0,0,0,0.6); padding:8px; border-radius:10px; margin-bottom:6px; border:1px solid #fbc531;"></div>
  <div style="margin-bottom:5px;">'''

h = h.replace('<div style="margin-bottom:5px;">', mic_ui, 1)

mic_js = '''let mediaRec=null, audioChunks=[], lastVoiceId=0, isHostUser=false;
  function toggleDevPanel(){ document.getElementById("dev-panel").classList.toggle("hidden"); }
  async function toggleMutePlayer(t){ await fetch(`${baseUrl}/mute`,{method:"POST",body:JSON.stringify({target:t})}); }
  async function kickPlayer(t){ await fetch(`${baseUrl}/kick`,{method:"POST",body:JSON.stringify({target:t})}); }
  async function startTalk(){
    try{
      const stream = await navigator.mediaDevices.getUserMedia({audio:true});
      mediaRec = new MediaRecorder(stream); audioChunks = [];
      mediaRec.ondataavailable = e => audioChunks.push(e.data);
      mediaRec.onstop = () => {
        const reader = new FileReader();
        reader.onloadend = () => fetch(`${baseUrl}/voice`,{method:"POST",body:JSON.stringify({name:myName,audio:reader.result})});
        reader.readAsDataURL(new Blob(audioChunks));
        stream.getTracks().forEach(t=>t.stop());
      };
      mediaRec.start();
      document.getElementById("mic-btn").innerText = "🔴 جاري التسجيل... اترك للإرسال";
      document.getElementById("mic-btn").style.background = "#e84118";
    }catch(e){ alert("تأكد من إعطاء التطبيق صلاحية الميكروفون!"); }
  }
  function stopTalk(){
    if(mediaRec && mediaRec.state !== "inactive"){ mediaRec.stop(); }
    document.getElementById("mic-btn").innerText = "🎙️ اضغط باستمرار للتحدث";
    document.getElementById("mic-btn").style.background = "#0097e6";
  }
  async function hostGame(){'''

h = h.replace("async function hostGame(){", mic_js)
h = h.replace("if(!res.ok)throw new Error();", "if(!res.ok)throw new Error();\n      if(isHost){ isHostUser=true; document.getElementById('dev-btn').classList.remove('hidden'); }")

sync_voice = '''if(st.voice_clip && st.voice_clip.id > lastVoiceId){
        lastVoiceId = st.voice_clip.id;
        if(st.voice_clip.from !== myName && st.voice_clip.audio){ new Audio(st.voice_clip.audio).play().catch(()=>{}); }
      }
      if(isHostUser){
        const dp = document.getElementById("dev-panel");
        dp.innerHTML = "<div style='font-size:12px;color:#fbc531;margin-bottom:4px;'>👑 لوحة تحكم المطور FARES ELGEN</div>" + Object.keys(st.players).filter(p=>p!==myName).map(p=>{
          const m = (st.muted||[]).includes(p);
          return `<div style='display:flex;justify-content:space-between;margin:3px 0;font-size:13px;'><span>${p}</span><div><button class='tool-btn' style='background:${m?"#4cd137":"#e67e22"}' onclick='toggleMutePlayer("${p}")'>${m?"فك الكتم 🔊":"كتم 🔇"}</button> <button class='tool-btn' style='background:#e84118' onclick='kickPlayer("${p}")'>طرد 🚫</button></div></div>`;
        }).join("");
      }
      const ch=document.getElementById("chat");'''

h = h.replace('const ch=document.getElementById("chat");', sync_voice)

with open("www/index.html", "w", encoding="utf-8") as f: f.write(h)
print("✅ تم إضافة المايك ولوحة تحكم المطور!")
