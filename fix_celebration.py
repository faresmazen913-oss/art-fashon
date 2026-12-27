with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

start = h.find("if(st.messages.length>lastMsgCount){")
end = h.find("const ch=document.getElementById(\"chat\");")

new_block = """if(st.messages.length > lastMsgCount){
        const newMsgs = st.messages.slice(lastMsgCount);
        for(let m of newMsgs){
          if(m.includes("جابها صح")){
            launchConfetti(); playWinSound();
            const winnerName = m.split(" ")[1];
            const wb = document.getElementById("win-banner");
            wb.innerHTML = `🎉 ألف مبروك يا ${winnerName}! 🎉<br><span style="font-size:26px; color:#c23616;">+100 نقطة 🏆</span>`;
            wb.classList.remove("hidden");
            setTimeout(() => wb.classList.add("hidden"), 3200);
          }
        }
        lastMsgCount = st.messages.length;
      }
      """

h = h[:start] + new_block + h[end:]
with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم تفعيل بانر الاحتفال والكونفيتي وصوت الفوز 100%!")
