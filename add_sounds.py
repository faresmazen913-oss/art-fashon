with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

sound_code = """let lastTickSec = -1;
  const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  function playTone(freq, dur, type="sine", vol=0.15) {
    try {
      if (audioCtx.state === "suspended") audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type;
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
      gain.gain.setValueAtTime(vol, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
      osc.connect(gain); gain.connect(audioCtx.destination);
      osc.start(); osc.stop(audioCtx.currentTime + dur);
    } catch(e) {}
  }
  function playWinSound() {
    playTone(523.25, 0.15, "triangle", 0.25);
    setTimeout(() => playTone(659.25, 0.15, "triangle", 0.25), 120);
    setTimeout(() => playTone(783.99, 0.35, "triangle", 0.3), 240);
  }
  function launchConfetti(){"""

h = h.replace("function launchConfetti(){", sound_code)

# إضافة التكتكة في آخر 10 ثواني داخل syncState
old_timer = 'fill.style.background=st.time_left<20?"#ff4757":"#38ef7d";'
new_timer = '''fill.style.background=st.time_left<=10?"#ff4757":"#38ef7d";
      if(st.drawer && st.time_left > 0 && st.time_left <= 10 && st.time_left !== lastTickSec){
        lastTickSec = st.time_left;
        playTone(st.time_left <= 3 ? 950 : 750, 0.08, "square", 0.12);
      }'''

h = h.replace(old_timer, new_timer)

# إضافة صوت الفوز مع الكونفيتي عند الحصول على +100
h = h.replace('if(st.messages[st.messages.length-1].includes("+100"))launchConfetti();',
              'if(st.messages[st.messages.length-1].includes("+100")){ launchConfetti(); playWinSound(); }')

with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم إضافة تكتكة الساعة في آخر 10 ثواني وصوت الاحتفال بنجاح!")
