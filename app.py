
import math
import time

while True:
    try:
        a = input("Do you want to find the square root of a float or an integer? [float/integer]: ")

        if a.lower() == "float":
            b = float(input("Enter the number: "))
            original = b
            ans = math.sqrt(b)
            print("The square root of", b, "is:", ans)

        elif a.lower() == "integer" or a.lower() == "int":
            c = int(input("Enter the number: "))
            original = c
            ans = math.sqrt(c)
            print("The square root of", c, "is:", ans)

        else:
            print("ONLY FLOAT OR INTEGER!")
            continue

        # Square the answer to check the computer's accuracy
        u = ans * ans

        d = input("Do you want to check the computer's accuracy? [y/n]: ")

        if d.lower() == "yes" or d.lower() == "y":
            print("Entered number:", original)
            print("Computer's answer:", ans)
            print("Answer multiplied by itself:", u)

        elif d.lower() == "no" or d.lower() == "n":
            print("Accuracy check skipped.")
            continue

        if math.isclose(u, original):
            time.sleep(2)
            print("Computer was correct.")
        else:
            print("Sorry, the computer was either wrong or there was no square root for", original, ".")

    except ValueError:
        print("Invalid input! Please enter a valid number.")
