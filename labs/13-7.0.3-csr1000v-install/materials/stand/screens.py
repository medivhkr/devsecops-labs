import os
import socket
import sys
import time

folder = sys.argv[1].replace("\\", "/")
os.makedirs(folder, exist_ok=True)
monitor = None
while monitor is None:
    try:
        monitor = socket.create_connection(("127.0.0.1", 5001), 1)
    except OSError:
        time.sleep(1)

start, last = time.time(), b""
while time.time() - start < int(sys.argv[2]):
    path = "{}/{:03.0f}.png".format(folder, time.time() - start)
    monitor.sendall("screendump {} -f png\n".format(path).encode())
    time.sleep(2)
    monitor.recv(65536)
    with open(path, "rb") as picture:
        data = picture.read()
    if data == last:
        os.remove(path)
    last = data
