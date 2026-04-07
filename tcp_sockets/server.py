#open two terminal and run python3 server.py first then python3 client.py ,(or use python )
import socket

# Create socket
server = socket.socket()

# Bind IP and Port
server.bind(('localhost', 12345))

# Listen for client
server.listen(1)

print("Waiting for connection...")

# Accept connection
conn, addr = server.accept()
print("Connected to:", addr)

# Receive data
data = conn.recv(1024).decode()
print("Client says:", data)

# Send response
conn.send("Hello from Server".encode())

conn.close()