with open("www/index.html", "r", encoding="utf-8") as f:
    h = f.read()

old_join = h[h.find("async function joinRoom()"):h.find("async function startConnection")]
new_join = """async function joinRoom(){
    const code = document.getElementById("room-code").value.trim();
    if(!code) return alert("اكتب كود الغرفة السري اللي ظاهر عند المضيف!");
    const candidates = [window.location.hostname, "192.168.43.1", "10.30.138.192", "192.168.137.1", "localhost"].filter(Boolean);
    for(let ip of candidates){
      try{
        const res = await fetch(`http://${ip}:8080/state`, {signal: AbortSignal.timeout(800)});
        if(res.ok){ await startConnection(ip, false, code); return; }
      }catch(e){}
    }
    alert("مش لاقي الغرفة! تأكد إنك متصل بواي فاي المضيف وإن السيرفر شغال.");
  }
  """

h = h.replace(old_join, new_join)
with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("✅ تم حذف خانة IP وتفعيل البحث التلقائي عن الغرفة بالكود السري فقط!")
