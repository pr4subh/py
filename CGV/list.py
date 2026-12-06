import matplotlib.pyplot as plt

def _dda_line_algo(x1, y1, x2, y2):

    del_x = x2 - x1
    del_y = y2 - y1

    steps = max(abs(del_x), abs(del_y))

    x_inc = del_x / steps
    y_inc = del_y / steps

    x, y = x1, y1

    X = []
    Y = []

    for i in range(steps + 1):
        X.append(x)
        Y.append(y)

        x = x + x_inc
        y = y + y_inc

    return X, Y
   


x1 = int(input("x1: "))
y1 = int(input("y1: "))

x2 = int(input("x2: "))
y2 = int(input("y2: "))



X, Y = _dda_line_algo(x1, y1, x2, y2)

plt.plot(X, Y, marker='o', ms=8, mfc = 'red')
plt.axis('equal')
plt.grid(True)
plt.title("DDA LINE ALGO")
plt.show()





