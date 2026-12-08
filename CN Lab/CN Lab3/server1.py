import socket

s = socket.socket()

s.bind(('localhost', 9999))

s.listen(5)
print("Waiting for connection")

while True:
    c, addr = s.accept()
    print("Got connection from client")

    data = c.recv(1024).decode()

    name, roll, marks = data.split("|")

    file = open("students.txt", "a")

    file.write("Name: " + name + "\n")
    file.write("Roll Number: " + roll + "\n")
    file.write("Marks: " + marks + "\n")
    file.write("--------------------\n")

    file.close()

    c.send(bytes("Student record saved successfully", "utf-8"))

    c.close()