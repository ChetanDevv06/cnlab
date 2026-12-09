import socket

s = socket.socket()

s.bind(('localhost', 12345))

s.listen(1)

print("Waiting for client...")

c, addr = s.accept()

print("Client connected")

while True:
    msg = c.recv(1024).decode()
    print("Client:", msg)

    if msg == "[bye]":
        break

    reply = input("Enter message: ")
    c.send(reply.encode())

    if reply == "[bye]":
        break

c.close()
s.close()