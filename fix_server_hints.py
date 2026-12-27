with open("server.py", "r", encoding="utf-8") as f:
    s = f.read()

# 1. إظهار عدد الحروف من أول ثانية، وأول حرف عند الثانية 60
old_res = 'res = dict(state); res["time_left"] = max(0, int(state["round_end"] - time.time())) if state["drawer"] else 0; res["room_code"] = state["secret_pin"]'
new_res = '''res = dict(state)
            tl = max(0, int(state["round_end"] - time.time())) if state["drawer"] else 0
            res["time_left"] = tl
            res["room_code"] = state["secret_pin"]
            w = state["word"]
            if state["drawer"] and w:
                if tl <= 60:
                    res["hint"] = w[0] + " " + " ".join("_" if c != " " else "  " for c in w[1:]) + f" ({len(w)} حروف)"
                else:
                    res["hint"] = " ".join("_" if c != " " else "  " for c in w) + f" ({len(w)} حروف)"
            else:
                res["hint"] = ""'''

s = s.replace(old_res, new_res)

# 2. ضمان منح +50 نقطة للرسام عند أول إجابة صحيحة
old_win = '''if text == state["word"]:
                    state["players"][name] += 100; state["guessed"].append(name); state["messages"].append(f"🎉 {name} جابها صح (+100)!")
                    if len(state["guessed"]) >= len(state["players"]) - 1: start_new_round()'''

new_win = '''if text == state["word"]:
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
                        start_new_round()'''

s = s.replace(old_win, new_win)

with open("server.py", "w", encoding="utf-8") as f:
    f.write(s)
print("✅ تم تفعيل التلميحات الفورية ومكافأة الـ +50 نقطة للرسام!")
