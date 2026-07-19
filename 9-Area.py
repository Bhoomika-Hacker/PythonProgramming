import math

print("AREA AND PERIMETER CALCULATOR")
print("1. Square")
print("2. Circle")
print("3. Triangle")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    side = float(input("Enter side of square: "))

    area = side * side
    perimeter = 4 * side

    print("Area of Square =", area)
    print("Perimeter of Square =", perimeter)

elif choice == 2:
    radius = float(input("Enter radius of circle: "))

    area = math.pi * radius * radius
    perimeter = 2 * math.pi * radius

    print("Area of Circle =", area)
    print("Perimeter (Circumference) of Circle =", perimeter)

elif choice == 3:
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
    print("Invalid Choice")