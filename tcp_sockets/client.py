import socket

# Create socket
client = socket.socket()

# Connect to server
client.connect(('localhost', 12345))

# Send message
client.send("Hello Server".encode())

# Receive response
data = client.recv(1024).decode()
print("Server says:", data)

client.close()