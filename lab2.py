def crc(data, gen):
    data = list(data)

    for i in range(len(data) - len(gen) + 1):
        if data[i] == '1':
            for j in range(len(gen)):
                data[i + j] = str(int(data[i + j]) ^ int(gen[j]))

    return ''.join(data[-(len(gen) - 1):])


print("CRC ERROR DETECTION")

print("1. CRC-8")
print("2. CRC-10")
print("3. CRC-16")
print("4. CRC-32")

choice = int(input("Enter choice: "))

if choice == 1:
    gen = "100000111"
elif choice == 2:
    gen = "11000110011"
elif choice == 3:
    gen = "11000000000000101"
else:
    gen = "100000100110000010001110110110111"

data = input("Enter data bits: ")

# Generate CRC
temp = data + '0' * (len(gen) - 1)
remainder = crc(temp, gen)

transmitted = data + remainder

print("CRC:", remainder)
print("Transmitted Data:", transmitted)

# Check received data
received = input("Enter received data: ")
remainder = crc(received, gen)

if '1' in remainder:
    print("Error Detected")
else:
    print("No Error detected")