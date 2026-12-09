print("selective repeat arq")

n = 20

print("sending frames:")
for i in range(1, n + 1):
    print("frame", i, "sent")

count = int(input("enter number of frames received: "))

received = []

print("enter received frame numbers:")
for i in range(count):
    received.append(int(input()))

print("retransmitting missing frames:")

for i in range(1, n + 1):
    if i not in received:
        print("resending frame:", i)

print("all frames transmitted successfully")