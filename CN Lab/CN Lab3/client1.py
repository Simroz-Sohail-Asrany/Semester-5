import socket

s = socket.socket()

s.connect(('localhost', 9999))

name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

data = name + "|" + roll + "|" + marks

s.send(bytes(data, "utf-8"))

print(s.recv(1024).decode())

s.close()