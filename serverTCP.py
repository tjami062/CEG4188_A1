import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(("", 53333)); s.listen(1)
c, _ = s.accept()
data = c.recv(1024)

print("Server Received", data.decode("utf-8", "replace"))
c.sendall(b"back at you TCP")
c.close(); s.close()
