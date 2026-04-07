import socket

server = socket.socket()
server.bind(('localhost', 12345))
server.listen(1)

conn, addr = server.accept()

data = conn.recv(1024)
conn.send(data)   # echo back ie server sends same msg back