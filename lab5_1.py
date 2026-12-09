print("STOP AND WAIT ARQ")

n = 20
i = 1

while i <= n:
    print("Sending Frame:", i)

    ack = input("ACK received? (y/n): ")

    if ack == 'y':
        print("Frame", i, "Received")
        i += 1
    else:
        print("Resending Frame:", i)

print("All frames transmitted successfully")