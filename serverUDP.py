import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("", 53444))
data, addr=s.recvfrom(1024)
print("Server Received:", data.decode("utf-8", "replace"))
s.sendto(b"back at you UDP", addr)
s.close()