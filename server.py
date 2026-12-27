from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import json, random, time, os

CATEGORIES = {
    "كوكتيل": ["مهرج", "قرصان", "زومبي", "شبح", "نينجا", "روبوت", "ديناصور", "أخطبوط", "بطريق", "صاروخ", "توك توك", "كشري", "اللمبي", "سبونج بوب", "سبايدر مان", "تاج", "هرم", "بركان", "جزيرة", "ساحر", "ملك", "وحش", "فانوس", "نظارة", "بيتزا", "بطيخ", "آيس كريم", "شمس", "قمر", "قطة", "كلب", "أسد", "فيل", "زرافة"],
    "مواقف تضحك": ["مهرج", "قرصان", "زومبي", "شبح", "حرامي", "ساحر", "وحش", "روبوت", "ديناصور", "غوريلا", "تمساح", "ضفدع", "صرصار", "نحلة", "خفاش", "بومة"],
    "حاجات مصرية": ["عربية فول", "كشري", "طعمية", "فانوس رمضان", "عروسة المولد", "توك توك", "ميكروباص", "قهوة بلدي", "شبشب زنوبة", "أنبوبة", "عصير قصب", "أهرامات", "أبو الهول", "برج القاهرة", "محشي", "ملوخية"],
    "مشاهد كوميدية": ["اللمبي", "توم وجيري", "سبونج بوب", "سبايدر مان", "باتمان", "سوبر مان", "الجوكر", "ميكي ماوس", "بكار", "هاري بوتر", "الكبير أوي", "تيتانيك"],
    "أفلام ومسلسلات": ["اللمبي", "إسماعيل ياسين", "عادل إمام", "سبايدر مان", "باتمان", "تيتانيك", "الكبير أوي", "الفيل الأزرق", "هاري بوتر", "الجوكر", "الناظر", "عسل أسود", "توم وجيري", "بكار", "جعفر العمدة"],
    "أكلات ومشروبات": ["كشري", "ملوخية", "شاورما", "بطيخ", "فراولة", "آيس كريم", "شاي", "قهوة", "برجر", "بطاطس", "محشي", "طعمية", "فول", "مانجو", "كيكة", "بسبوسة", "كنافة", "مكرونة", "فراخ", "سمك"],
    "حيوانات وطيور": ["زرافة", "فيل", "تمساح", "بطريق", "أخطبوط", "نمر", "قرد", "سلحفاة", "فراشة", "نحلة", "دولفين", "طاووس", "ثعبان", "حصان", "جمل", "بومة", "صقر", "قرش", "حوت", "باندا"],
    "رياضة وكورة": ["محمد صلاح", "الأهلي", "الزمالك", "كريستيانو رونالدو", "ميسي", "كأس العالم", "ضربة جزاء", "حارس مرمى", "كرة سلة", "تنس", "سباحة", "ملاكمة", "كارت أحمر", "ملعب", "صافرة", "ميدالية"],
    "دول ومعالم": ["الأهرامات", "برج إيفل", "الكعبة", "برج خليفة", "أبو الهول", "برج القاهرة", "سور الصين العظيم", "تمثال الحرية", "مصر", "السعودية", "فرنسا", "إيطاليا", "البرازيل", "النيل"],
    "ألعاب وكرتون": ["ببجي", "ماين كرافت", "سبونج بوب", "ناروتو", "سوبر ماريو", "فيفا", "فري فاير", "سونيك", "بيكاتشو", "كونان", "غامبول", "بن تن", "روبلوكس", "فورتنايت"],
    "مهن ووظائف": ["دكتور", "مهندس", "رائد فضاء", "طيار", "شيف", "ساحر", "ظابط", "رجل مطافي", "مدرس", "حلاق", "رسام", "مصور", "غواص", "فلاح", "ميكانيكي"]
}

rooms = {}

def norm(t):
    return t.strip().replace("أ","ا").replace("إ","ا").replace("آ","ا").replace("ة","ه").replace("ى","ي")

def get_room(pin):
    if pin not in rooms:
        rooms[pin] = {
            "players": {}, "teams": {}, "team_scores": {"red": 0, "blue": 0}, "mode": "ffa",
            "drawer": None, "drawers": [], "word": "", "category": "كوكتيل",
            "actions": [], "messages": [], "guessed": [], "used_words": [],
            "used_reroll": [], "surrender_votes": [], "voice_clip": {"id": 0, "from": "", "audio": ""},
            "reaction": {"id": 0, "emoji": ""}, "sabotage": {"type": "", "until": 0},
            "round_end": 0, "round_num": 0, "secret_pin": pin, "max_rounds": 5, "game_over": False
        }
    return rooms[pin]

def start_new_round(st):
    names = list(st["players"].keys())
    if len(names) < 2:
        st["drawer"] = None; st["drawers"] = []; return
    if st["round_num"] >= st["max_rounds"]:
        st["game_over"] = True; st["drawer"] = None; st["drawers"] = []
        st["messages"].append("🏆 انتهت اللعبة! شوفوا منصة التتويج!"); return

    st["round_num"] += 1; st["game_over"] = False
    st["actions"] = []; st["guessed"] = []; st["surrender_votes"] = []
    st["sabotage"] = {"type": "", "until": 0}
    st["round_end"] = time.time() + 120
    st["quake_at"] = random.randint(65, 95)
    st["smoke_at"] = random.randint(25, 55)

    pool = [w for w in CATEGORIES.get(st["category"], CATEGORIES["كوكتيل"]) if w not in st["used_words"]]
    if not pool:
        st["used_words"] = []; pool = CATEGORIES.get(st["category"], CATEGORIES["كوكتيل"])
    st["word"] = random.choice(pool)
    st["used_words"].append(st["word"])

    if st.get("mode") == "teams":
        active_team = "red" if st["round_num"] % 2 == 1 else "blue"
        t_players = [p for p, t in st["teams"].items() if t == active_team and p in st["players"]]
        if not t_players:
            active_team = "blue" if active_team == "red" else "red"
            t_players = [p for p, t in st["teams"].items() if t == active_team and p in st["players"]]
        chosen = random.sample(t_players, min(2, len(t_players)))
        st["drawers"] = chosen; st["drawer"] = " و ".join(chosen)
        st["messages"].append(f"⚔️ الجولة {st['round_num']}: دور الفريق {'الأحمر 🔴' if active_team=='red' else 'الأزرق 🔵'} ({st['drawer']})!")
    else:
        d = names[(st["round_num"] - 1) % len(names)]
        st["drawers"] = [d]; st["drawer"] = d
        st["messages"].append(f"🔥 الجولة {st['round_num']}/{st['max_rounds']} - دور {d}!")

class CloudHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args): pass
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
    def do_OPTIONS(self): self.send_response(200); self._cors(); self.end_headers()

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/?"):
            self.send_response(200); self._cors(); self.send_header("Content-type", "text/html; charset=utf-8"); self.end_headers()
            with open("www/index.html", "rb") as f: self.wfile.write(f.read())
        elif self.path.startswith("/state"):
            pin = "1234"
            if "pin=" in self.path: pin = self.path.split("pin=")[1].split("&")[0]
            st = get_room(pin)
            if st["drawer"] and not st["game_over"] and time.time() > st["round_end"]:
                if len(st["guessed"]) == 0:
                    for d in st["drawers"]:
                        if d in st["players"]: st["players"][d] += 50
                        if st.get("mode") == "teams" and d in st["teams"]: st["team_scores"][st["teams"][d]] += 50
                    st["messages"].append(f"⏱️ خلص الوقت ومحدش عرفها! الرسام كسب +50! الكلمة: {st['word']}")
                else:
                    st["messages"].append(f"⏱️ خلص الوقت! الكلمة: {st['word']}")
                start_new_round(st)

            tl_now = max(0, int(st["round_end"] - time.time())) if st["drawer"] else 0
            if st["drawer"] and not st["game_over"]:
                if st.get("quake_at") and abs(tl_now - st["quake_at"]) <= 1 and st["sabotage"]["type"] != "quake":
                    st["sabotage"] = {"type": "quake", "until": time.time() + 5}; st["quake_at"] = 0
                    st["messages"].append("⚡ مفاجأة! زلزال قوي ضرب السبورة!")
                elif st.get("smoke_at") and abs(tl_now - st["smoke_at"]) <= 1 and st["sabotage"]["type"] != "smoke":
                    st["sabotage"] = {"type": "smoke", "until": time.time() + 5}; st["smoke_at"] = 0
                    st["messages"].append("🌫️ مفاجأة! قنبلة دخان غطت السبورة!")
            if st["sabotage"]["type"] and time.time() > st["sabotage"]["until"]:
                st["sabotage"] = {"type": "", "until": 0}

            res = dict(st)
            res["time_left"] = tl_now; res["room_code"] = pin
            w = st["word"]
            if st["drawer"] and w:
                if tl_now <= 30 and len(w) > 2: res["hint"] = w[0] + " " + w[1] + " " + " ".join("_" if c != " " else "  " for c in w[2:]) + f" ({len(w)} حروف)"
                elif tl_now <= 60: res["hint"] = w[0] + " " + " ".join("_" if c != " " else "  " for c in w[1:]) + f" ({len(w)} حروف)"
                else: res["hint"] = " ".join("_" if c != " " else "  " for c in w) + f" ({len(w)} حروف)"
            else: res["hint"] = ""
            self.send_response(200); self._cors(); self.send_header("Content-type", "application/json; charset=utf-8"); self.end_headers()
            self.wfile.write(json.dumps(res).encode("utf-8"))

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8"))
        pin = str(data.get("pin", "1234")).strip()
        if self.path == "/join":
            name = data["name"].strip()
            if data.get("is_host"):
                pin = str(random.randint(1000, 9999))
                while pin in rooms: pin = str(random.randint(1000, 9999))
                st = get_room(pin)
                st["category"] = data.get("category", "كوكتيل")
                st["max_rounds"] = int(data.get("max_rounds", 5))
                st["mode"] = data.get("mode", "ffa")
            else:
                if pin not in rooms:
                    self.send_response(403); self._cors(); self.end_headers(); return
                st = rooms[pin]
            if name and name not in st["players"]:
                st["players"][name] = 0
                if st.get("mode") == "teams":
                    reds = list(st["teams"].values()).count("red")
                    blues = list(st["teams"].values()).count("blue")
                    t = "red" if reds <= blues else "blue"
                    st["teams"][name] = t
                    st["messages"].append(f"{'🔴' if t=='red' else '🔵'} انضم {name}! كود الغرفة: {pin}")
                else:
                    st["messages"].append(f"✨ انضم {name}! كود الغرفة السري: {pin}")
                if len(st["players"]) >= 2 and not st["drawer"] and not st["game_over"]: start_new_round(st)
            self.send_response(200); self._cors(); self.send_header("Content-type", "application/json"); self.end_headers()
            self.wfile.write(json.dumps({"pin": pin}).encode("utf-8")); return

        st = get_room(pin)
        if self.path == "/action" and data["name"] in st["drawers"]: st["actions"].append(data["action"])
        elif self.path == "/undo" and data["name"] in st["drawers"] and st["actions"]:
cat << 'EOF' >> cloud_server.py
            lid = st["actions"][-1].get("id"); st["actions"] = [a for a in st["actions"] if a.get("id") != lid]
        elif self.path == "/clear" and data["name"] in st["drawers"]: st["actions"] = []
        elif self.path == "/reroll" and data["name"] in st["drawers"] and data["name"] not in st["used_reroll"]:
            st["used_reroll"].append(data["name"])
            pool = [w for w in CATEGORIES.get(st["category"], CATEGORIES["كوكتيل"]) if w not in st["used_words"]]
            if not pool: st["used_words"] = []; pool = CATEGORIES.get(st["category"], CATEGORIES["كوكتيل"])
            st["word"] = random.choice(pool); st["used_words"].append(st["word"]); st["actions"] = []
            st["messages"].append(f"🔄 {data['name']} غير الكلمة!")
        elif self.path == "/surrender" and data["name"] in st["players"] and data["name"] not in st["surrender_votes"] and st["drawer"]:
            st["surrender_votes"].append(data["name"])
            if len(st["surrender_votes"]) >= len(st["players"]):
                st["messages"].append(f"🏳️ الكل استسلم! الكلمة: {st['word']}"); start_new_round(st)
        elif self.path == "/voice": st["voice_clip"] = {"id": time.time(), "from": data["name"], "audio": data["audio"]}
        elif self.path == "/react": st["reaction"] = {"id": time.time(), "emoji": data.get("emoji", "😂")}
        elif self.path == "/restart":
            for p in st["players"]: st["players"][p] = 0
            st.update({"team_scores": {"red": 0, "blue": 0}, "round_num": 0, "game_over": False, "messages": ["🔄 جولة جديدة!"]}); start_new_round(st)
        elif self.path == "/guess":
            name, text = data["name"], data["text"].strip()
            if name not in st["drawers"] and name not in st["guessed"] and not st["game_over"]:
                if norm(text) == norm(st["word"]):
                    st["players"][name] += 100; st["guessed"].append(name)
                    if st.get("mode") == "teams" and name in st["teams"]: st["team_scores"][st["teams"][name]] += 100
                    st["messages"].append(f"🎉 {name} جابها صح وكسب +100 نقطة!")
                    start_new_round(st)
                else: st["messages"].append(f"💬 {name}: {text}")
        self.send_response(200); self._cors(); self.end_headers()

port = int(os.environ.get("PORT", 8080))
print(f"🌍 Cloud Server running on port {port}...")
ThreadingHTTPServer(("0.0.0.0", port), CloudHandler).serve_forever()
