import socket
import threading

HOST = "127.0.0.1"
PORT = 8080

# 1. ساخت سوکت TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 2. وصل کردن سوکت به آدرس و پورت
server.bind((HOST, PORT))

# 3. گوش دادن برای اتصال
server.listen(1)
print(f"سرور روی پورت {PORT} منتظر کلاینت است...")

# 4. قبول کردن اتصال کلاینت
conn, addr = server.accept()
print(f"کلاینت وصل شد: {addr}")


def receive():
    while True:
        data = conn.recv(1024)
        if not data:
            print("کلاینت قطع شد.")
            break
        print("\nکلاینت:", data.decode())


# دریافت پیام‌ها در یک thread جدا
threading.Thread(target=receive, daemon=True).start()

# ارسال پیام‌هایی که تایپ می‌کنیم
try:
    while True:
        msg = input()
        conn.send(msg.encode())
except (KeyboardInterrupt, EOFError, BrokenPipeError):
    pass

conn.close()
server.close()
