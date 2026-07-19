import math

print("SURFACE AREA AND VOLUME CALCULATOR")
print("1. Cube")
print("2. Cylinder")
print("3. Cone")
print("4. Cuboid")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    side = float(input("Enter side of cube: "))

    surface_area = 6 * side * side
    volume = side ** 3

    print("Surface Area of Cube =", surface_area)
    print("Volume of Cube =", volume)

elif choice == 2:
    radius = float(input("Enter radius of cylinder: "))
    height = float(input("Enter height of cylinder: "))

    surface_area = 2 * math.pi * radius * (radius + height)
    volume = math.pi * radius * radius * height

    print("Surface Area of Cylinder =", surface_area)
    print("Volume of Cylinder =", volume)

elif choice == 3:
    radius = float(input("Enter radius of cone: "))
    height = float(input("Enter height of cone: "))

    slant_height = math.sqrt(radius ** 2 + height ** 2)

    surface_area = math.pi * radius * (radius + slant_height)
    volume = (1 / 3) * math.pi * radius * radius * height

    print("Surface Area of Cone =", surface_area)
    print("Volume of Cone =", volume)

elif choice == 4:
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    height = float(input("Enter height: "))

    surface_area = 2 * (length * width + width * height + length * height)
    volume = length * width * height

    print("Surface Area of Cuboid =", surface_area)
    print("Volume of Cuboid =", volume)

else:
    print("Invalid Choice")