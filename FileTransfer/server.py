import socket

# Create socket
server = socket.socket()

# Bind
server.bind(('localhost', 12345))

# Listen
server.listen(1)

print("Waiting for connection...")

# Accept connection
conn, addr = server.accept()
print("Connected to:", addr)

# Open file to write
file = open("received.txt", "wb")

# Receive data
data = conn.recv(1024)
while data:
    file.write(data)
    data = conn.recv(1024)

file.close()
conn.close()

print("File received successfully")