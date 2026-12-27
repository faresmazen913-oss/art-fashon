with open("server.py", "r", encoding="utf-8") as f:
    s = f.read()

old_hint = '''            if state["drawer"] and w:
                if tl <= 60:
                    res["hint"] = w[0] + " " + " ".join("_" if c != " " else "  " for c in w[1:]) + f" ({len(w)} حروف)"
                else:
                    res["hint"] = " ".join("_" if c != " " else "  " for c in w) + f" ({len(w)} حروف)"'''

new_hint = '''            if state["drawer"] and w:
                if tl <= 30:
                    res["hint"] = w[0] + " " + " ".join("_" if c != " " else "  " for c in w[1:]) + f" ({len(w)} حروف)"
                elif tl <= 60:
                    res["hint"] = " ".join("_" if c != " " else "  " for c in w) + f" ({len(w)} حروف)"
                else:
                    res["hint"] = ""'''

s = s.replace(old_hint, new_hint)
with open("server.py", "w", encoding="utf-8") as f:
    f.write(s)
print("✅ تم ظبط التلميح عند 60 ثانية وأول حرف عند 30 ثانية!")
