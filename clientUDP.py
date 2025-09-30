import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
msg = b"Hello UDP"
print(msg.decode())
s.sendto(msg, ("127.0.0.1", 53444))
print(s.recvfrom(1024)[0])
s.close()