def get_valid_bits(prompt, expected_len):
    while True:
        # Remove spaces so both "1011" and "1 0 1 1" work
        data = input(prompt).replace(" ", "")
        if len(data) == expected_len and all(bit in ('0', '1') for bit in data):
            return list(data)
        print(f"Invalid input. Enter exactly {expected_len} bits (0s and 1s).")

r = int(input("Enter rows: "))
c = int(input("Enter columns: "))
matrix = []

# 1. Read original data
for i in range(r):
    matrix.append(get_valid_bits(f"Enter data for row {i + 1} ({c} bits): ", c))

# 2. Add odd parity bit to each row
for i in range(r):
    ones = matrix[i].count('1')
    matrix[i].append('1' if ones % 2 == 0 else '0')

# 3. Calculate odd parity row for all columns (including the new parity column)
last = []
for j in range(c + 1):
    ones = sum(1 for i in range(r) if matrix[i][j] == '1')
    last.append('1' if ones % 2 == 0 else '0')

matrix.append(last)

print("\nTransmitted Matrix (2D Odd Parity):")
for row in matrix:
    print(''.join(row))

# 4. Read received data
print("\nEnter received matrix:")
received = []
for i in range(r + 1):
    received.append(get_valid_bits(f"Enter row {i + 1} ({c + 1} bits): ", c + 1))

# 5. Detect errors (in odd parity, an even number of 1s indicates an error)
row_errors = [i for i in range(r + 1) if received[i].count('1') % 2 == 0]
col_errors = [
    j for j in range(c + 1)
    if sum(1 for i in range(r + 1) if received[i][j] == '1') % 2 == 0
]

if not row_errors and not col_errors:
    print("No Error Detected")
elif len(row_errors) == 1 and len(col_errors) == 1:
    print(f"Single-Bit Error Detected at Row {row_errors[0] + 1}, Column {col_errors[0] + 1}")
else:
    print("Multiple Errors Detected")