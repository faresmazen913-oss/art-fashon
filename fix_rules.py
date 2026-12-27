with open("server.py", "r", encoding="utf-8") as f:
    s = f.read()

# 1. عند انتهاء الوقت ومحدش عرف الرسمة -> الرسام ياخد 50 نقطة
old_timeout = s[s.find('if state["drawer"] and not state["game_over"] and time.time() > state["round_end"]:'):s.find('res = dict(state)')]
new_timeout = '''if state["drawer"] and not state["game_over"] and time.time() > state["round_end"]:
                if len(state["guessed"]) == 0 and state["drawer"] in state["players"]:
                    state["players"][state["drawer"]] += 50
                    state["messages"].append(f"⏱️ خلص الوقت ومحدش عرفها! الرسام {state['drawer']} كسب +50 نقطة! الكلمة: {state['word']}")
                else:
                    state["messages"].append(f"⏱️ خلص الوقت! الكلمة كانت: {state['word']}")
                start_new_round()
            '''
s = s.replace(old_timeout, new_timeout)

# 2. أول واحد يجاوب صح ياخد 100 نقطة وينقل للجولة التالية فوراً (بدون نقاط للرسام)
old_guess = s[s.find('if text == state["word"]:'):s.find('else: state["messages"].append(f"💬 {name}: {text}")')]
new_guess = '''if text == state["word"]:
                    state["players"][name] += 100
                    state["guessed"].append(name)
                    state["messages"].append(f"🎉 {name} جابها صح وكسب +100 نقطة! جولة جديدة...")
                    start_new_round()
                '''
s = s.replace(old_guess, new_guess)

with open("server.py", "w", encoding="utf-8") as f:
    f.write(s)
print("✅ تم تحديث القواعد بنجاح 100%!")
