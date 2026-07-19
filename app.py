import math


def show_variables_example():
    example_string = "ManavRachna!"

    print("\nExample: Variables and Strings")
    print('example_string = "ManavRachna!"')
    print("Printed value:", example_string)


def arithmetic_menu():
    print("\nArithmetic Operations")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Back")

    while True:
        choice = input("Choose an operation (1-5): ")

        if choice == "5":
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Addition =", num1 + num2)

        elif choice == "2":
            print("Subtraction =", num1 - num2)

        elif choice == "3":
            print("Multiplication =", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero")
            else:
                print("Division =", num1 / num2)


# 1. Area and Perimeter Program

def area_perimeter_menu():

    print("\nArea and Perimeter Calculator")
    print("1. Square")
    print("2. Circle")
    print("3. Triangle")
    print("4. Back")

    while True:

        choice = input("Choose shape (1-4): ")

        if choice == "4":
            break

        if choice == "1":

            side = float(input("Enter side of square: "))

            area = side * side
            perimeter = 4 * side

            print("Area of Square =", area)
            print("Perimeter of Square =", perimeter)


        elif choice == "2":

            radius = float(input("Enter radius of circle: "))

            area = math.pi * radius * radius
            perimeter = 2 * math.pi * radius

            print("Area of Circle =", area)
            print("Perimeter of Circle =", perimeter)


        elif choice == "3":

            base = float(input("Enter base of triangle: "))
            height = float(input("Enter height of triangle: "))
            side1 = float(input("Enter first side: "))
            side2 = float(input("Enter second side: "))
            side3 = float(input("Enter third side: "))

            area = 0.5 * base * height
            perimeter = side1 + side2 + side3

            print("Area of Triangle =", area)
            print("Perimeter of Triangle =", perimeter)


        else:
            print("Invalid choice")


# 2. Surface Area and Volume Program

def surface_volume_menu():

    print("\nSurface Area and Volume Calculator")
    print("1. Cube")
    print("2. Cylinder")
    print("3. Cone")
    print("4. Cuboid")
    print("5. Back")


    while True:

        choice = input("Choose object (1-5): ")


        if choice == "5":
            break


        if choice == "1":

            side = float(input("Enter side of cube: "))

            surface_area = 6 * side * side
            volume = side ** 3

            print("Surface Area of Cube =", surface_area)
            print("Volume of Cube =", volume)


        elif choice == "2":

            radius = float(input("Enter radius of cylinder: "))
            height = float(input("Enter height of cylinder: "))

            surface_area = 2 * math.pi * radius * (radius + height)
            volume = math.pi * radius * radius * height

            print("Surface Area of Cylinder =", surface_area)
            print("Volume of Cylinder =", volume)


        elif choice == "3":

            radius = float(input("Enter radius of cone: "))
            height = float(input("Enter height of cone: "))

            slant_height = math.sqrt(radius**2 + height**2)

            surface_area = math.pi * radius * (radius + slant_height)
            volume = (1/3) * math.pi * radius * radius * height

            print("Surface Area of Cone =", surface_area)
            print("Volume of Cone =", volume)


        elif choice == "4":

            length = float(input("Enter length of cuboid: "))
            width = float(input("Enter width of cuboid: "))
            height = float(input("Enter height of cuboid: "))


            surface_area = 2 * (length*width + width*height + length*height)

            volume = length * width * height


            print("Surface Area of Cuboid =", surface_area)
            print("Volume of Cuboid =", volume)


        else:
            print("Invalid choice")



def main():

    print("Welcome to Simple Python Application")

    while True:

        print("\nMain Menu")
        print("1. Show Variables Example")
        print("2. Arithmetic Operations")
        print("3. Area and Perimeter Calculator")
        print("4. Surface Area and Volume Calculator")
        print("5. Exit")


        choice = input("Select option (1-5): ")


        if choice == "1":

            show_variables_example()


        elif choice == "2":

            arithmetic_menu()


        elif choice == "3":

            area_perimeter_menu()


        elif choice == "4":

            surface_volume_menu()


        elif choice == "5":

            print("Goodbye!")
            break


        else:

            print("Please select valid option")



if __name__ == "__main__":
    main()