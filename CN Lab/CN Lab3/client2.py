import socket

s = socket.socket()

s.connect(('localhost', 9999))

grade_points = input("Enter Grade Points: ")

s.send(bytes(grade_points, "utf-8"))

print(s.recv(1024).decode())

s.close()