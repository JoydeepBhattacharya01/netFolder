import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    msg = input("Client: ")
    client.sendto(msg.encode(), ('localhost', 12345))

    data, _ = client.recvfrom(1024)
    print("Server:", data.decode())