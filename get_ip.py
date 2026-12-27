import socket
def get_room_code():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
    except:
        ip = "192.168.43.1"
    parts = ip.split(".")
    return f"{parts[2]}.{parts[3]}" if len(parts) == 4 else "43.1"
print("كود الغرفة:", get_room_code())
