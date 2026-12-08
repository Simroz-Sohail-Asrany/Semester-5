import socket

s = socket.socket()

s.bind(('localhost', 9999))

s.listen(5)
print("Waiting for connection")

while True:
    c, addr = s.accept()
    print("Got connection from client")

    grade_points = float(c.recv(1024).decode())

    if grade_points == 4:
        result = "Letter Grade: A\nPercent Grade: 93-100"
    elif grade_points == 3.7:
        result = "Letter Grade: A-\nPercent Grade: 90-92"
    elif grade_points == 3.3:
        result = "Letter Grade: B+\nPercent Grade: 87-89"
    elif grade_points == 3:
        result = "Letter Grade: B\nPercent Grade: 83-86"
    elif grade_points == 2.7:
        result = "Letter Grade: B-\nPercent Grade: 80-82"
    elif grade_points == 2.3:
        result = "Letter Grade: C+\nPercent Grade: 77-79"
    elif grade_points == 2:
        result = "Letter Grade: C\nPercent Grade: 73-76"
    elif grade_points == 1.7:
        result = "Letter Grade: C-\nPercent Grade: 70-72"
    elif grade_points == 1.3:
        result = "Letter Grade: D+\nPercent Grade: 67-69"
    elif grade_points == 1:
        result = "Letter Grade: D\nPercent Grade: 65-66"
    elif grade_points == 0:
        result = "Letter Grade: F\nPercent Grade: Below 65"
    else:
        result = "Invalid Grade Points"

    c.send(bytes(result, "utf-8"))

    c.close()