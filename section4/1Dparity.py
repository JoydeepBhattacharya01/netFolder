data = input("Enter binary data: ")

count = data.count('1')

if count % 2 == 0:
    parity = '0'
else:
    parity = '1'

print("Data with parity:", data + parity)

#input 100111