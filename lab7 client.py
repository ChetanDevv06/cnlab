import socket

s = socket.socket()
s.connect(('localhost', 12345))

print("1. Stop and Wait")
print("2. Go Back N")
print("3. Selective Repeat")

choice = int(input("Enter choice: "))

n = 20

if choice == 1:
    window = 1
elif choice == 2:
    window = 5
else:
    window = 5

i = 1

while i <= n:
    end = min(i + window - 1, n)

    for j in range(i, end + 1):
        msg = "Frame " + str(j)
        s.send(msg.encode())

    for j in range(i, end + 1):
        ack = s.recv(1024).decode()
        print("ACK received:", ack)

    i = end + 1

s.send("END".encode())
s.close()

print("All 20 frames transmitted")