import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(('localhost', 12345))

while True:
    data, addr = server.recvfrom(1024)
    print("Client:", data.decode())

    msg = input("Server: ")
    server.sendto(msg.encode(), addr)