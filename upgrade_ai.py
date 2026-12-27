with open("www/ai.js", "r", encoding="utf-8") as f: code = f.read()

old_ai_guess = code[code.find("const guesses ="):code.find("aiTimer = setInterval")]
new_ai_guess = """const roastMsgs = [
      "🤖 بوت الجن: إيه الشخبطة دي؟ ارسم عدل!",
      "🤖 بوت الجن: مش فاهم حاجة من الخطوط دي!",
      "🤖 بوت الجن: محتاج تفاصيل أكتر عشان أعرفها...",
      "🤖 بوت الجن: قربت أفهم بس كمل الرسمة!"
    ];
    let gIdx = 0;
    aiDrawStep = setInterval(() => {
      // تحليل حقيقي للرسمة: عدد الخطوط وتنوع الألوان والمساحة المغطاة
      const totalStrokes = localActions.length;
      const uniqueColors = new Set(localActions.map(a => a.c)).size;
      let minX=999, maxX=0, minY=999, maxY=0;
      localActions.forEach(a => {
        if(a.x1){ minX=Math.min(minX,a.x1); maxX=Math.max(maxX,a.x1); minY=Math.min(minY,a.y1); maxY=Math.max(maxY,a.y1); }
      });
      const area = (maxX - minX) * (maxY - minY);

      if(totalStrokes < 18 || area < 4000){
        addSoloChat(roastMsgs[gIdx % roastMsgs.length]);
        gIdx++;
        return;
      }
      // لن يجاوب صح إلا لو الرسمة كبيرة ومفصلة بجد (أكتر من 35 خط أو فيها ألوان متعددة)
      if(totalStrokes >= 35 || (totalStrokes >= 22 && uniqueColors >= 2)){
        clearInterval(aiDrawStep);
        aiScore += 100;
        addSoloChat(`🎉 بوت الجن 🤖: أيوه كده رسمة فنان! الكلمة (${aiCurrentWord}) +100 نقطة!`);
        launchConfetti(); playWinSound();
        setTimeout(nextSoloRound, 2500);
      } else {
        addSoloChat("🤖 بوت الجن: شكلها حلو بس ناقصها شوية تفاصيل أو ألوان!");
      }
    }, 5000);
  }

  """

code = code.replace(old_ai_guess, new_ai_guess)
with open("www/ai.js", "w", encoding="utf-8") as f: f.write(code)
print("✅ تم ترقية ذكاء البوت ليحلل الرسمة بجد!")
