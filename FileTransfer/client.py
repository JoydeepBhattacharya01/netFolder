import socket

# Create socket
client = socket.socket()

# Connect to server
client.connect(('localhost', 12345))

# Open file to send
file = open("file.txt", "rb")

# Send data
data = file.read(1024)
while data:
    client.send(data)
    data = file.read(1024)

file.close()
client.close()

print("File sent successfully")