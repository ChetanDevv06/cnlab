print("SELECTIVE REPEAT ARQ")

n = 20

print("Sending frames:")
for i in range(1, n + 1):
    print("Frame", i, "sent")

count = int(input("Enter number of frames received: "))

received = []

print("Enter received frame numbers:")
for i in range(count):
    received.append(int(input()))

print("Retransmitting missing frames:")

for i in range(1, n + 1):
    if i not in received:
        print("Resending Frame:", i)

print("All frames transmitted successfully")