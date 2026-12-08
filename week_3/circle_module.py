import math

def area(radius):
    return math.pi * radius ** 2

def circumference(radius):
    return 2 * math.pi * radius

if __name__ == "__main__":
    radius = float(input("Enter the radius of the circle: "))
    area_of_circle = area(radius)
    circumference_of_circle = circumference(radius)

    print(f"Area of circle with radius {radius}: {area_of_circle}")
    print(f"Circumference of circle with radius {radius}: {circumference_of_circle}")