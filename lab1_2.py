def generate_parity(data_bits):
    ones = data_bits.count('1')
    parity_bit = '0' if ones % 2 == 0 else '1'
    return data_bits + parity_bit

def check_parity(received_bits):
    ones = received_bits.count('1')

    if ones % 2 == 0:
        print("\nNo Error Detected.")
    else:
        print("\nError Detected in Transmission.")

print("1D - PARITY CHECK")

data = input("Enter data bits: ")

transmitted = generate_parity(data)

print("Data with Parity Bit:", transmitted)

received = input("Enter received bits: ")

check_parity(received)