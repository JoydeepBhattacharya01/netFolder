import socket

# Create UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind IP and port
server.bind(('localhost', 12345))

print("UDP Server is ready...")

# Receive data
data, addr = server.recvfrom(1024)
print("Client says:", data.decode())

# Send response
server.sendto("Hello from UDP Server".encode(), addr)