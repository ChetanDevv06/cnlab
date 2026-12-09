import socket

s = socket.socket()

s.connect(('localhost', 12345))

print("Connected to server")

while True:
    msg = input("Enter message: ")
    s.send(msg.encode())

    if msg == "[bye]":
        break

    reply = s.recv(1024).decode()
    print("Server:", reply)

    if reply == "[bye]":
        break

s.close()