data = input("Enter binary data: ")

# Split into 4-bit chunks
chunks = [data[i:i+4] for i in range(0, len(data), 4)]

total = 0
for c in chunks:
    total += int(c, 2)

# Wrap around carry
while total > 15:
    total = (total & 15) + (total >> 4)

# 1's complement
checksum = bin(~total & 0b1111)[2:].zfill(4)

print("Checksum:", checksum)

#enter data 101010