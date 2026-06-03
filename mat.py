import matplotlib.pyplot as plt

def showPlot():
    
    user_equation = input(str("Choose equation type: \n 1. Linear \n 2. Quadratic \n 3. Cubic: "))

    if user_equation == "1":
        ## using y = ax + b,
        ## where a is substitued for i in the for loop

        a = int(input("Enter the value for a: "))
        b = int(input("Enter the value for b: "))
        user_x = int(input("Enter X value to highlight: "))

        x = []
        y = []
        
        for i in range(-10, 10):
            x.append(i)
            y.append(i * a + b)

        y_value = user_x * a + b
        x_value = user_x

        plt.plot(x, y, label="Linear")
        plt.xlabel("X-Axis")
        plt.ylabel("Y-Axis")

        plt.scatter([x_value], [y_value])
        plt.legend()
        plt.show()

    elif user_equation == "2":
        ## using ax² + bx + c = 0
        ## x is substituted for i

        a = int(input("Enter the value for a: "))
        b = int(input("Enter the value for b: "))
        c = int(input("Enter the value for c: "))
        user_x = int(input("Enter X value to highlight: "))

        x = []
        y = []

        for i in range(-10, 10):

            equation = a * (i ** 2) + b * i + c

            x.append(i)
            y.append(equation)

        y_val = user_x * user_x * a + b * user_x + c
        x_val = user_x

        plt.plot(x, y, label="Quadratic")
        plt.xlabel("X-Axis")
        plt.ylabel("Y-Axis")

        plt.scatter([x_val], [y_val], color="green")
        plt.legend()
        plt.show()

    elif user_equation == "3":
        ## using ax³ + bx + c = 0
        ## x is substituted for i

        a = int(input("Enter the value for a: "))
        b = int(input("Enter the value for b: "))
        c = int(input("Enter the value for c: "))
        d = int(input("Enter the value for d: "))
        user_x = int(input("Enter X value to highlight: "))

        x = []
        y = []

        for i in range(-10, 10):

            equation = (a * i ** 3) +  (b  * i ** 2) + (c * i) + d

            x.append(i)
            y.append(equation)

        y_val = (a * user_x ** 3) + (b * user_x ** 2) + (c * user_x) + d
        x_val = user_x

        plt.plot(x, y, label="Cubic")
        plt.xlabel("X-Axis")
        plt.ylabel("Y-Axis")

        plt.scatter([x_val], [y_val], color="orange")
        plt.legend()
        plt.show()


while True:
    showPlot()

    user_input = str(input("Would you want to try this again: "))
    yes = ["yes", "Yes", "Yeah", "Yea"]

    if user_input in yes:
        showPlot()
    else:
        print("Thanks! See you again")