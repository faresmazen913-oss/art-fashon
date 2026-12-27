with open("server.py", "r", encoding="utf-8") as f: s = f.read()
s = s.replace('"guessed": []', '"guessed": [], "muted": [], "voice_clip": {"id": 0, "from": "", "audio": ""}')
s = s.replace('res["room_code"] = state["secret_pin"]', 'res["room_code"] = state["secret_pin"]; res["muted"] = state["muted"]; res["voice_clip"] = state["voice_clip"]')

extra_routes = '''elif self.path == "/voice":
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
        elif self.path == "/restart":'''

s = s.replace('elif self.path == "/restart":', extra_routes)
with open("server.py", "w", encoding="utf-8") as f: f.write(s)
print("✅ تم تحديث السيرفر بالمايك ولوحة تحكم المطور!")
