const AI_DRAWINGS = {
  "شمس": [
    {t:"circle", x:180, y:140, r:45, c:"#fbc531", s:6},
    {t:"fill", x:180, y:140, c:"#fbc531"},
    {t:"line", x1:180, y1:60, x2:180, y2:85, c:"#fa8231", s:5},
    {t:"line", x1:180, y1:195, x2:180, y2:220, c:"#fa8231", s:5},
    {t:"line", x1:100, y1:140, x2:125, y2:140, c:"#fa8231", s:5},
    {t:"line", x1:235, y1:140, x2:260, y2:140, c:"#fa8231", s:5},
    {t:"line", x1:125, y1:85, x2:142, y2:102, c:"#fa8231", s:5},
    {t:"line", x1:218, y1:178, x2:235, y2:195, c:"#fa8231", s:5}
  ],
  "هرم": [
    {t:"line", x1:180, y1:70, x2:90, y2:220, c:"#fa8231", s:5},
    {t:"line", x1:90, y1:220, x2:270, y2:220, c:"#fa8231", s:5},
    {t:"line", x1:270, y1:220, x2:180, y2:70, c:"#fa8231", s:5},
    {t:"fill", x:180, y:160, c:"#fbc531"},
    {t:"line", x1:145, y1:130, x2:215, y2:130, c:"#795548", s:3},
    {t:"line", x1:120, y1:175, x2:240, y2:175, c:"#795548", s:3}
  ],
  "بيتزا": [
    {t:"line", x1:180, y1:60, x2:100, y2:230, c:"#fa8231", s:6},
    {t:"line", x1:180, y1:60, x2:260, y2:230, c:"#fa8231", s:6},
    {t:"line", x1:100, y1:230, x2:260, y2:230, c:"#795548", s:10},
    {t:"fill", x:180, y:160, c:"#fbc531"},
    {t:"circle", x:180, y:130, r:10, c:"#e84118", s:6},
    {t:"circle", x:155, y:185, r:10, c:"#e84118", s:6},
    {t:"circle", x:205, y:190, r:10, c:"#e84118", s:6}
  ],
  "تفاحة": [
    {t:"circle", x:180, y:160, r:55, c:"#e84118", s:6},
    {t:"fill", x:180, y:160, c:"#e84118"},
    {t:"line", x1:180, y1:105, x2:185, y2:75, c:"#795548", s:6},
    {t:"circle", x:205, y:85, r:12, c:"#4cd137", s:5}
  ],
  "عربية": [
    {t:"line", x1:80, y1:180, x2:280, y2:180, c:"#00a8ff", s:6},
    {t:"line", x1:80, y1:180, x2:80, y2:145, c:"#00a8ff", s:6},
    {t:"line", x1:80, y1:145, x2:125, y2:145, c:"#00a8ff", s:6},
    {t:"line", x1:125, y1:145, x2:150, y2:105, c:"#00a8ff", s:6},
    {t:"line", x1:150, y1:105, x2:225, y2:105, c:"#00a8ff", s:6},
    {t:"line", x1:225, y1:105, x2:250, y2:145, c:"#00a8ff", s:6},
    {t:"line", x1:250, y1:145, x2:280, y2:145, c:"#00a8ff", s:6},
    {t:"line", x1:280, y1:145, x2:280, y2:180, c:"#00a8ff", s:6},
    {t:"circle", x:125, y:185, r:20, c:"#000000", s:6},
    {t:"circle", x:235, y:185, r:20, c:"#000000", s:6}
  ],
  "شجرة": [
    {t:"line", x1:170, y1:240, x2:170, y2:150, c:"#795548", s:18},
    {t:"line", x1:190, y1:240, x2:190, y2:150, c:"#795548", s:18},
    {t:"circle", x:180, y:115, r:55, c:"#4cd137", s:6},
    {t:"fill", x:180, y:115, c:"#4cd137"}
  ],
  "قطة": [
    {t:"circle", x:180, y:160, r:50, c:"#000000", s:5},
    {t:"line", x1:140, y1:125, x2:135, y2:85, c:"#000000", s:5},
    {t:"line", x1:135, y1:85, x2:165, y2:112, c:"#000000", s:5},
    {t:"line", x1:220, y1:125, x2:225, y2:85, c:"#000000", s:5},
    {t:"line", x1:225, y1:85, x2:195, y2:112, c:"#000000", s:5},
    {t:"circle", x:162, y:148, r:5, c:"#00a8ff", s:4},
    {t:"circle", x:198, y:148, r:5, c:"#00a8ff", s:4},
    {t:"line", x1:110, y1:160, x2:145, y2:165, c:"#000000", s:3},
    {t:"line", x1:215, y1:165, x2:250, y2:160, c:"#000000", s:3}
  ],
  "قلب": [
    {t:"line", x1:180, y1:220, x2:115, y2:145, c:"#e84118", s:6},
    {t:"line", x1:180, y1:220, x2:245, y2:145, c:"#e84118", s:6},
    {t:"circle", x:147, y:130, r:34, c:"#e84118", s:6},
    {t:"circle", x:213, y:130, r:34, c:"#e84118", s:6},
    {t:"fill", x:180, y:165, c:"#e84118"}
  ]
};

window.soloMode = false;
let soloRound = 0, soloMax = 5, mySoloScore = 0, aiScore = 0, aiCurrentWord = "", aiTimer = null, aiTimeLeft = 90, aiDrawStep = null;
const USER_WORDS = ["أسد", "طيارة", "ساعة", "نظارة", "تليفون", "سمكة", "قمر", "كتاب", "مفتاح", "صاروخ", "عنب", "مركب", "كرسي", "تلفزيون", "عجلة", "شمسية", "تاج", "كاميرا", "شمعة", "سلم"];

window.startSoloAI = function(){
  myName = document.getElementById("username").value.trim() || "فارس";
  soloMax = parseInt(document.getElementById("rounds-select").value) || 5;
  window.soloMode = true; soloRound = 0; mySoloScore = 0; aiScore = 0;
  document.getElementById("login-box").classList.add("hidden");
  document.getElementById("game-box").classList.remove("hidden");
  document.getElementById("room-badge").innerText = "🤖 بوت الجن";
  const sbtn = document.getElementById("surrender-btn"); if(sbtn) sbtn.classList.add("hidden");
  const sab = document.getElementById("sabotage-bar"); if(sab) sab.classList.add("hidden");
  nextSoloRound();
};

function addSoloChat(msg){
  const ch = document.getElementById("chat");
  ch.innerHTML += `<div>${msg}</div>`;
  ch.scrollTop = ch.scrollHeight;
}

function nextSoloRound(){
  clearInterval(aiTimer); clearInterval(aiDrawStep);
  if(soloRound >= soloMax){
    document.getElementById("game-box").classList.add("hidden");
    document.getElementById("podium-box").classList.remove("hidden");
    const list = [[myName, mySoloScore], ["بوت الجن 🤖", aiScore]].sort((a,b)=>b[1]-a[1]);
    document.getElementById("podium-list").innerHTML = list.map(([p,s],i)=>`<div class="podium-item ${i===0?'first':''}">${i===0?'👑':'🥈'} ${p}: ${s} نقطة</div>`).join("");
    return;
  }
  soloRound++; aiTimeLeft = 90;
  localActions = []; redrawAll([]);
  document.getElementById("round-info").innerText = `الجولة ${soloRound}/${soloMax}`;
  document.getElementById("scores").innerHTML = `<span class="badge">👤 ${myName}: ${mySoloScore}</span><span class="badge">🤖 بوت الجن: ${aiScore}</span>`;
  document.getElementById("hint-bar").innerText = "";

  if(soloRound % 2 === 1){
    isDrawer = false;
    document.getElementById("drawer-tools").classList.add("hidden");
    document.getElementById("guess-area").classList.remove("hidden");
    const keys = Object.keys(AI_DRAWINGS);
    aiCurrentWord = keys[Math.floor(Math.random() * keys.length)];
    document.getElementById("status-bar").innerText = "🤖 بوت الجن بيرسم... خمن الكلمة!";
    addSoloChat(`🎨 الجولة ${soloRound}: بوت الجن 🤖 بدأ يرسم!`);

    const steps = AI_DRAWINGS[aiCurrentWord];
    let idx = 0;
    aiDrawStep = setInterval(() => {
      if(idx >= steps.length){ clearInterval(aiDrawStep); return; }
      const st = steps[idx++];
      if(st.t === "circle"){
        ctx.strokeStyle = st.c; ctx.lineWidth = st.s;
        ctx.beginPath(); ctx.arc(st.x, st.y, st.r, 0, Math.PI*2); ctx.stroke();
      } else if(st.t === "fill"){
        floodFill(st.x, st.y, st.c);
      } else {
        applyAction({type:"line", x1:st.x1, y1:st.y1, x2:st.x2, y2:st.y2, c:st.c, s:st.s});
      }
    }, 850);
  } else {
    isDrawer = true;
    document.getElementById("drawer-tools").classList.remove("hidden");
    document.getElementById("guess-area").classList.add("hidden");
    aiCurrentWord = USER_WORDS[Math.floor(Math.random() * USER_WORDS.length)];
    document.getElementById("status-bar").innerText = `🖌️ دورك! ارسم: [ ${aiCurrentWord} ]`;
    addSoloChat(`🔥 الجولة ${soloRound}: دورك ترسم وبوت الجن هيخمن!`);

    const roastMsgs = [
      "🤖 بوت الجن: إيه الشخبطة دي؟ ارسم عدل!",
      "🤖 بوت الجن: لسه مش واضحة... كمل الرسمة!",
      "🤖 بوت الجن: قربت أفهمها!"
    ];
    let gIdx = 0;
    aiDrawStep = setInterval(() => {
      const totalStrokes = localActions.length;
      if(totalStrokes < 10){
        addSoloChat("🤖 بوت الجن: ارسم شوية خطوط الأول عشان أخمن!");
        return;
      }
      if(totalStrokes >= 20 && gIdx >= 1){
        clearInterval(aiDrawStep);
        aiScore += 100;
        addSoloChat(`🎉 بوت الجن 🤖 عرفها (${aiCurrentWord}) وكسب +100 نقطة!`);
        launchConfetti(); playWinSound();
        setTimeout(nextSoloRound, 2500);
      } else {
        addSoloChat(roastMsgs[gIdx % roastMsgs.length]);
        gIdx++;
      }
    }, 4500);
  }

  aiTimer = setInterval(() => {
    aiTimeLeft--;
    document.getElementById("timer-fill").style.width = ((aiTimeLeft/90)*100) + "%";
    if(!isDrawer && aiTimeLeft === 50) document.getElementById("hint-bar").innerText = `💡 تلميح: ${aiCurrentWord.length} حروف`;
    if(!isDrawer && aiTimeLeft === 25) document.getElementById("hint-bar").innerText = `💡 أول حرف: ${aiCurrentWord[0]}`;
    if(aiTimeLeft <= 0){
      addSoloChat(`⏱️ خلص الوقت! الكلمة كانت: ${aiCurrentWord}`);
      nextSoloRound();
    }
  }, 1000);
}

window.addEventListener("load", () => {
  const origSend = window.sendGuess;
  window.sendGuess = async function(){
    if(!window.soloMode) return origSend();
    const inp = document.getElementById("guess-input");
    const txt = inp.value.trim();
    if(!txt) return;
    inp.value = "";
    const norm = s => s.replace(/[أإآ]/g,"ا").replace(/ة/g,"ه").replace(/ى/g,"ي");
    if(!isDrawer && norm(txt) === norm(aiCurrentWord)){
      mySoloScore += 100;
      addSoloChat(`🎉 ${myName} جابها صح (+100 نقطة)!`);
      launchConfetti(); playWinSound();
      const wb = document.getElementById("win-banner");
      wb.innerHTML = `🎉 ألف مبروك يا ${myName}! 🎉<br><span style="font-size:26px; color:#c23616;">+100 نقطة 🏆</span>`;
      wb.classList.remove("hidden");
      setTimeout(() => wb.classList.add("hidden"), 2500);
      setTimeout(nextSoloRound, 2500);
    } else {
      addSoloChat(`💬 ${myName}: ${txt}`);
    }
  };

  const origRest = window.restartGame;
  window.restartGame = async function(){
    if(!window.soloMode) return origRest();
    document.getElementById("podium-box").classList.add("hidden");
    document.getElementById("game-box").classList.remove("hidden");
    soloRound = 0; mySoloScore = 0; aiScore = 0;
    nextSoloRound();
  };
});
