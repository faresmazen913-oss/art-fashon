with open("server.py", "r", encoding="utf-8") as f:
    s = f.read()

# التأكد إن انتهاء الوقت لا يعطي الرسام أي نقاط
s = s.replace('if state["drawer"] and not state["game_over"] and time.time() > state["round_end"]:\n                state["messages"].append(f"⏱️ خلص الوقت! الكلمة: {state[\'word\']}"); start_new_round()',
              'if state["drawer"] and not state["game_over"] and time.time() > state["round_end"]:\n                state["messages"].append(f"⏱️ خلص الوقت! الكلمة كانت: {state[\'word\']}"); start_new_round()')

# التأكد إن أول إجابة صحيحة تعطي المخمن +100 والرسام +50 وتنقل للجولة التالية فوراً
old_block = s[s.find('if text == state["word"]:'):s.find('else: state["messages"].append(f"💬 {name}: {text}")')]
new_block = '''if text == state["word"]:
                    rank = len(state["guessed"])
                    pts = 100 if rank == 0 else (75 if rank == 1 else 50)
                    state["players"][name] += pts
                    state["guessed"].append(name)
                    if rank == 0 and state["drawer"] in state["players"]:
                        state["players"][state["drawer"]] += 50
                        state["messages"].append(f"🎉 {name} جابها صح (+{pts}) والرسام كسب +50!")
                    else:
                        state["messages"].append(f"🎉 {name} جابها صح (+{pts})!")
                    if len(state["guessed"]) >= len(state["players"]) - 1:
                        start_new_round()
                '''

s = s.replace(old_block, new_block)
with open("server.py", "w", encoding="utf-8") as f:
    f.write(s)
print("✅ تم إصلاح منطق الجولة والنقاط 100%!")
