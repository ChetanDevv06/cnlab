import socket

s = socket.socket()
s.bind(('localhost', 12345))
s.listen(1)

print("Server waiting...")
c, addr = s.accept()
print("Client connected")

while True:
    data = c.recv(1024).decode()

    if data == "END":
        break

    print("Received:", data)
    c.send(data.encode())

c.close()
s.close()