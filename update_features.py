with open("server.py", "r", encoding="utf-8") as f:
    s = f.read()

# 1. زيادة الوقت إلى 120 ثانية
s = s.replace("time.time() + 90", "time.time() + 120")

# 2. إضافة متغيرات تغيير الكلمة والاستسلام
s = s.replace('"used_words": []', '"used_words": [], "used_reroll": [], "surrender_votes": []')

# تصفير التصويت عند بدء جولة جديدة
s = s.replace('state["guessed"] = [];', 'state["guessed"] = []; state["surrender_votes"] = [];')

# عند إنشاء غرفة جديدة للمضيف
s = s.replace('"round_num": 0,', '"round_num": 0, "used_reroll": [], "surrender_votes": [],')

# إضافة مسارات /reroll و /surrender في do_POST
old_restart = 'elif self.path == "/restart":'
new_routes = '''elif self.path == "/reroll":
            name = data["name"]
            if name == state["drawer"] and name not in state["used_reroll"] and not state["game_over"]:
                state["used_reroll"].append(name)
                pool = [w for w in CATEGORIES.get(state["category"], CATEGORIES["كوكتيل"]) if w not in state["used_words"]]
                if not pool:
                    state["used_words"] = []
                    pool = CATEGORIES.get(state["category"], CATEGORIES["كوكتيل"])
                state["word"] = random.choice(pool)
                state["used_words"].append(state["word"])
                state["actions"] = []
                state["messages"].append(f"🔄 {name} استخدم فرصته الوحيدة وغير الكلمة!")

        elif self.path == "/surrender":
            name = data["name"]
            if name in state["players"] and name not in state["surrender_votes"] and not state["game_over"] and state["drawer"]:
                state["surrender_votes"].append(name)
                total = len(state["players"])
                voted = len(state["surrender_votes"])
                state["messages"].append(f"🏳️ {name} طلب الاستسلام ({voted}/{total} موافقين)")
                if voted >= total:
                    state["messages"].append(f"🏳️ الكل وافق على الاستسلام! الكلمة كانت: {state['word']}")
                    start_new_round()

        elif self.path == "/restart":'''

s = s.replace(old_restart, new_routes)
with open("server.py", "w", encoding="utf-8") as f:
    f.write(s)
print("✅ تم تحديث السيرفر بالوقت الطويل وتغيير الكلمة والاستسلام!")
