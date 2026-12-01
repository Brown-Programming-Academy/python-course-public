############### Q2 ############
# This program asks for the circle's radius and outputs its area and circumference.

PI = 3.14159265359

def get_non_negative_float(radius_str):
    radius = float(radius_str)

    assert radius >= 0, "Radius must be possitive"

    return radius

def get_radius():

    while True:
        radius_str = input("Please enter the circle's radius: ")

        try:
            return get_non_negative_float(radius_str)
        except (ValueError, TypeError) as e:
            print(f"ValueError - {e}")
        except AssertionError as e:
            print(f"AssertionError - {e}")
        finally:
            print("Here there is something very important💯")

def calc_cycle(radius):
    # Calculate the area using the formula: π * r²
    area = PI * radius ** 2

    # Calculate the circumference using the formula: 2 * π * r
    circumference = 2 * PI * radius

    return area, circumference

# main
# Ask the user to enter the radius of the circle
radius = get_radius()
area, circumference = calc_cycle(radius)

# Display the results, rounded to 2 decimal places
print(f"The area is {area:.2f}")
print(f"The circumference is {circumference:.2f}")