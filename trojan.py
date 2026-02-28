import socket
IP = "192.168.1.XXX"
PORT = 443

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect((IP, PORT))
