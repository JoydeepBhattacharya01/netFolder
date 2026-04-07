import socket

client = socket.socket()
client.connect(('localhost', 12345))

msg = input("Enter message: ")
client.send(msg.encode())

data = client.recv(1024)
print("Echo:", data.decode())