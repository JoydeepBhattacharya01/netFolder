import socket

client = socket.socket()
client.connect(('localhost', 12345))

while True:
    msg = input("Enter message: ")
    client.send(msg.encode())

    data = client.recv(1024).decode()
    print("Echo:", data)