from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import json, random, time

CATEGORIES = {
    "كوكتيل": [
        "مهرج",
        "قرصان",
        "زومبي",
        "شبح",
        "نينجا",
        "روبوت",
        "ديناصور",
        "أخطبوط",
        "بطريق",
        "صاروخ",
        "توك توك",
        "كشري",
        "اللمبي",
        "سبونج بوب",
        "سبايدر مان",
        "تاج",
        "هرم",
        "بركان",
        "جزيرة",
        "ساحر",
        "ملك",
        "وحش",
        "فانوس",
        "نظارة",
        "بيتزا",
        "بطيخ",
        "آيس كريم",
        "شمس",
        "قمر",
        "قطة",
        "كلب",
        "أسد",
        "فيل",
        "زرافة"
    ],
    "أفلام ومسلسلات": [
        "اللمبي",
        "إسماعيل ياسين",
        "عادل إمام",
        "سبايدر مان",
        "باتمان",
        "تيتانيك",
        "الكبير أوي",
        "الفيل الأزرق",
        "هاري بوتر",
        "الجوكر",
        "الناظر",
        "عسل أسود",
        "توم وجيري",
        "بكار",
        "جعفر العمدة",
        "سوبر مان",
        "الأسد الملك",
        "طرزان",
        "سندريلا",
        "بينوكيو",
        "شريك",
        "الاختيار"
    ],
    "أكلات ومشروبات": [
        "كشري",
        "ملوخية",
        "شاورما",
        "بطيخ",
        "فراولة",
        "آيس كريم",
        "شاي",
        "قهوة",
        "برجر",
        "بطاطس",
        "محشي",
        "طعمية",
        "فول",
        "مانجو",
        "كيكة",
        "بسبوسة",
        "كنافة",
        "مكرونة",
        "فراخ",
        "سمك",
        "عصير قصب",
        "دوناتس",
        "فشار",
        "موز",
        "برتقال",
        "جبنة",
        "بيض",
        "عسل"
    ],
    "حيوانات وطيور": [
        "زرافة",
        "فيل",
        "تمساح",
        "بطريق",
        "أخطبوط",
        "نمر",
        "قرد",
        "سلحفاة",
        "فراشة",
        "نحلة",
        "دولفين",
        "طاووس",
        "ثعبان",
        "حصان",
        "جمل",
        "بومة",
        "صقر",
        "قرش",
        "حوت",
        "باندا",
        "ذئب",
        "خروف",
        "أرنب",
        "ديك",
        "كلب",
        "بقرة",
        "حمار",
        "بطة",
        "عصفورة",
        "نملة"
    ],
    "رياضة وكورة": [
        "محمد صلاح",
        "الأهلي",
        "الزمالك",
        "كريستيانو رونالدو",
        "ميسي",
        "كأس العالم",
        "ضربة جزاء",
        "حارس مرمى",
        "كرة سلة",
        "تنس",
        "سباحة",
        "ملاكمة",
        "كارت أحمر",
        "ملعب",
        "صافرة",
        "ميدالية",
        "شطرنج",
        "كرة قدم",
        "جون",
        "جمهور"
    ],
    "دول ومعالم": [
        "الأهرامات",
        "برج إيفل",
        "الكعبة",
        "برج خليفة",
        "أبو الهول",
        "برج القاهرة",
        "سور الصين العظيم",
        "تمثال الحرية",
        "مصر",
        "السعودية",
        "فرنسا",
        "إيطاليا",
        "البرازيل",
        "النيل",
        "الصحراء",
        "البحر الأحمر",
        "القدس"
    ],
    "ألعاب وكرتون": [
        "ببجي",
        "ماين كرافت",
        "سبونج بوب",
        "ناروتو",
        "سوبر ماريو",
        "فيفا",
        "فري فاير",
        "سونيك",
        "بيكاتشو",
        "كونان",
        "غامبول",
        "بن تن",
        "روبلوكس",
        "فورتنايت",
        "أمونج أس",
        "ميكي ماوس",
        "بطوط",
        "توم",
        "جيري"
    ],
    "مهن ووظائف": [
        "دكتور",
        "مهندس",
        "رائد فضاء",
        "طيار",
        "شيف",
        "ساحر",
        "ظابط",
        "رجل مطافي",
        "مدرس",
        "حلاق",
        "رسام",
        "مصور",
        "غواص",
        "فلاح",
        "ميكانيكي",
        "قاضي",
        "مذيع",
        "نجار",
        "حداد",
        "سواق"
    ],
    "مواقف تضحك": [
        "مهرج",
        "قرصان",
        "زومبي",
        "شبح",
        "حرامي",
        "ساحر",
        "وحش",
        "روبوت",
        "ديناصور",
        "غوريلا",
        "تمساح",
        "ضفدع",
        "صرصار",
        "نحلة",
        "خفاش",
        "بومة"
    ],
    "حاجات مصرية": [
        "عربية فول",
        "كشري",
        "طعمية",
        "فانوس رمضان",
        "عروسة المولد",
        "توك توك",
        "ميكروباص",
        "قهوة بلدي",
        "شبشب زنوبة",
        "أنبوبة",
        "عصير قصب",
        "أهرامات",
        "أبو الهول",
        "برج القاهرة",
        "محشي",
        "ملوخية"
    ],
    "مشاهد كوميدية": [
        "اللمبي",
        "توم وجيري",
        "سبونج بوب",
        "سبايدر مان",
        "باتمان",
        "سوبر مان",
        "الجوكر",
        "ميكي ماوس",
        "بكار",
        "هاري بوتر",
        "الكبير أوي",
        "تيتانيك"
    ]
}
state = {"players": {}, "drawer": None, "word": "", "category": "كوكتيل", "actions": [], "messages": [], "guessed": [], "muted": [], "voice_clip": {"id": 0, "from": "", "audio": ""}, "reaction": {"id": 0, "emoji": ""}, "used_words": [], "used_reroll": [], "surrender_votes": [], "round_end": 0, "round_num": 0, "used_reroll": [], "surrender_votes": [], "secret_pin": "1234", "max_rounds": 5, "game_over": False}

def norm(t):
    return t.strip().replace("أ","ا").replace("إ","ا").replace("آ","ا").replace("ة","ه").replace("ى","ي")

def start_new_round():
    names = list(state["players"].keys())
    if len(names) < 2: state["drawer"] = None; return
    if state["round_num"] >= state["max_rounds"]: state["game_over"] = True; state["drawer"] = None; state["messages"].append("🏆 انتهت اللعبة!"); return
    state["round_num"] += 1; state["game_over"] = False
    state["drawer"] = names[(state["round_num"] - 1) % len(names)]
    pool = [w for w in CATEGORIES.get(state["category"], CATEGORIES["كوكتيل"]) if w not in state["used_words"]]
    if not pool:
        state["used_words"] = []
        pool = CATEGORIES.get(state["category"], CATEGORIES["كوكتيل"])
    state["word"] = random.choice(pool)
    state["used_words"].append(state["word"])
    state["actions"] = []; state["guessed"] = []; state["surrender_votes"] = []; state["round_end"] = time.time() + 120
    state["quake_at"] = random.randint(65, 95)
    state["smoke_at"] = random.randint(25, 55)
    state["messages"].append(f"🔥 الجولة {state['round_num']}/{state['max_rounds']} - دور {state['drawer']}!")
class GameHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args): pass
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
    def do_OPTIONS(self): self.send_response(200); self._cors(); self.end_headers()
    def do_GET(self):
        if self.path == "/":
            self.send_response(200); self._cors(); self.send_header("Content-type", "text/html; charset=utf-8"); self.end_headers()
            with open("www/index.html", "rb") as f: self.wfile.write(f.read())
        elif self.path.startswith("/state"):
            if state["drawer"] and not state["game_over"] and time.time() > state["round_end"]:
                if len(state["guessed"]) == 0 and state["drawer"] in state["players"]:
                    state["players"][state["drawer"]] += 50
                    state["messages"].append(f"⏱️ خلص الوقت ومحدش عرفها! الرسام {state['drawer']} كسب +50 نقطة! الكلمة: {state['word']}")
                else:
                    state["messages"].append(f"⏱️ خلص الوقت! الكلمة كانت: {state['word']}")
                start_new_round()
            res = dict(state)
            tl = max(0, int(state["round_end"] - time.time())) if state["drawer"] else 0
            res["time_left"] = tl
            res["room_code"] = state["secret_pin"]; res["muted"] = state["muted"]; res["voice_clip"] = state["voice_clip"]; res["reaction"] = state["reaction"]
            w = state["word"]
            if state["drawer"] and w:
                if tl <= 30 and len(w) > 2:
                    res["hint"] = w[0] + " " + w[1] + " " + " ".join("_" if c != " " else "  " for c in w[2:]) + f" ({len(w)} حروف)"
                elif tl <= 60:
                    res["hint"] = w[0] + " " + " ".join("_" if c != " " else "  " for c in w[1:]) + f" ({len(w)} حروف)"
                else:
                    res["hint"] = " ".join("_" if c != " " else "  " for c in w) + f" ({len(w)} حروف)"
            else:
                res["hint"] = ""
            self.send_response(200); self._cors(); self.send_header("Content-type", "application/json; charset=utf-8"); self.end_headers()
            self.wfile.write(json.dumps(res).encode("utf-8"))
    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8"))
        if self.path == "/join":
            name = data["name"].strip()
            if data.get("is_host"):
                if data.get("max_rounds"):
                    state["max_rounds"] = int(data["max_rounds"])
                state.update({"players": {}, "drawer": None, "actions": [], "messages": [], "guessed": [], "muted": [], "voice_clip": {"id": 0, "from": "", "audio": ""}, "reaction": {"id": 0, "emoji": ""}, "used_words": [], "used_reroll": [], "surrender_votes": [], "round_num": 0, "used_reroll": [], "surrender_votes": [], "game_over": False, "secret_pin": str(random.randint(1000, 9999))})
                if data.get("category"): state["category"] = data["category"]
            elif str(data.get("pin", "")).strip() != str(state["secret_pin"]).strip():
                self.send_response(403); self._cors(); self.end_headers(); return
            if name and name not in state["players"]:
                state["players"][name] = 0; state["messages"].append(f"✨ انضم {name}!")
                if len(state["players"]) >= 2 and not state["drawer"] and not state["game_over"]: start_new_round()
        elif self.path == "/action" and data["name"] == state["drawer"]: state["actions"].append(data["action"])
        elif self.path == "/undo" and data["name"] == state["drawer"] and state["actions"]:
            lid = state["actions"][-1].get("id"); state["actions"] = [a for a in state["actions"] if a.get("id") != lid]
        elif self.path == "/clear" and data["name"] == state["drawer"]: state["actions"] = []
        elif self.path == "/reroll":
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

        elif self.path == "/react":
            state["reaction"] = {"id": time.time(), "emoji": data.get("emoji", "😂")}
        elif self.path == "/voice":
            if data["name"] not in state["muted"]:
                state["voice_clip"] = {"id": time.time(), "from": data["name"], "audio": data["audio"]}
        elif self.path == "/mute":
            target = data["target"]
            if target in state["muted"]: state["muted"].remove(target)
            else: state["muted"].append(target)
        elif self.path == "/kick":
            target = data["target"]
            if target in state["players"]:
                del state["players"][target]
                state["messages"].append(f"🚫 قام المطور بطرد {target} من الغرفة!")
        elif self.path == "/restart":
            for p in state["players"]: state["players"][p] = 0
            state.update({"round_num": 0, "used_reroll": [], "surrender_votes": [], "game_over": False, "messages": ["🔄 جولة جديدة!"]}); start_new_round()
        elif self.path == "/guess":
            name, text = data["name"], data["text"].strip()
            if name != state["drawer"] and name not in state["guessed"] and not state["game_over"]:
                if norm(text) == norm(state["word"]):
                    state["players"][name] += 100
                    state["guessed"].append(name)
                    state["messages"].append(f"🎉 {name} جابها صح وكسب +100 نقطة! جولة جديدة...")
                    start_new_round()
                else: state["messages"].append(f"💬 {name}: {text}")
        self.send_response(200); self._cors(); self.end_headers()

print("🔥 السيرفر الملكي شغال على 8080...")
ThreadingHTTPServer(("0.0.0.0", 8080), GameHandler).serve_forever()
