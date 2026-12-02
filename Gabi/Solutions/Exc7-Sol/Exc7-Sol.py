# Created for: Introduction to Programming, Ariel University
# Class guide - Exceptions and Assertions (try / except / else / finally, raise, assert)
#
# Every block is independent - copy it and run it on its own.
# Lines starting with "# >>" crash on purpose.

############### 1 - What is an exception? ############
# When Python can't do something, it stops and raises an exception.
# The error message tells us the TYPE of the exception.

# >> print([1, 2, 3][5])        # IndexError: list index out of range
# >> print(int("abc"))          # ValueError: invalid literal for int()
# >> print(10 / 0)              # ZeroDivisionError: division by zero
# >> print(x)                   # NameError: name 'x' is not defined
# >> print("3" + 4)             # TypeError: can only concatenate str to str

# TypeError  - the TYPE is wrong ("3" + 4)
# ValueError - the type is fine, but the VALUE is not (int("abc"))


############### 2 - try / except ############
# Put the risky code in try. If it crashes, Python jumps to except instead of dying.

try:
    num = int(input("Enter a number: "))
    print("Half of it is", num / 2)
except:
    print("That was not a number")

# Better: catch a SPECIFIC exception. A bare except hides every other bug too.
try:
    a = int(input("First number: "))
    b = int(input("Second number: "))
    print(a / b)
except ValueError:
    print("Could not convert to a number")
except ZeroDivisionError:
    print("Can't divide by zero")

# Only the line that crashed is skipped, everything after the except runs normally.
print("The program keeps going")

# else  - runs only if the try had NO exception
# finally - runs ALWAYS (good for clean-up, like closing a file)
try:
    n = int(input("Enter a number: "))
except ValueError:
    print("Not a number")
else:
    print("Great, you entered", n)
finally:
    print("Done")


############### 3 - Ask until valid (try inside a loop) ############
def ask_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a whole number")

age = ask_int("Age: ")
print("Next year you will be", age + 1)


############### 4 - raise: YOU decide something is wrong ############
# Sometimes Python is happy but the value makes no sense for our function.
# Then we raise an exception ourselves.

def percent_to_grade(p):
    if p < 0 or p > 100:
        raise ValueError("percent must be between 0 and 100")
    return p / 100 * 4

print(percent_to_grade(50))     # 2.0
# >> print(percent_to_grade(150))   # ValueError: percent must be between 0 and 100

# The caller can catch it
try:
    print(percent_to_grade(150))
except ValueError as e:         # "as e" gives us the message
    print("Problem:", e)        # Problem: percent must be between 0 and 100


############### 5 - Circle area with a checking helper ############
# One function does the math, a helper checks the argument.
# Wrong type -> TypeError. Right type but bad value -> ValueError.

import math

def check_radius(r):
    if not isinstance(r, (int, float)):
        raise TypeError("radius must be a number, got " + type(r).__name__)
    if r <= 0:
        raise ValueError("radius must be positive, got " + str(r))

def circle_area(r):
    check_radius(r)                 # if it raises, the next line never runs
    return math.pi * r ** 2

print(circle_area(2))               # 12.566370614359172
print(circle_area(0.5))             # 0.7853981633974483

# >> print(circle_area("5"))        # TypeError: radius must be a number, got str
# >> print(circle_area(-3))         # ValueError: radius must be positive, got -3

# Catching the different cases
for value in [2, -3, "5", 0]:
    try:
        print(value, "->", circle_area(value))
    except TypeError as e:
        print(value, "-> type problem:", e)
    except ValueError as e:
        print(value, "-> value problem:", e)
# 2 -> 12.566370614359172
# -3 -> value problem: radius must be positive, got -3
# 5 -> type problem: radius must be a number, got str
# 0 -> value problem: radius must be positive, got 0

# Stretch: True is also an int in Python, so circle_area(True) works (radius 1).
# How would you reject booleans? (hint: add a check on type(r) == bool)


############### 6 - assert ############
# assert condition, "message"
# If the condition is False -> AssertionError with the message. If True -> nothing happens.

def average(grades):
    assert len(grades) != 0, "no grades data"
    return sum(grades) / len(grades)

print(average([80, 90, 100]))       # 90.0
# >> print(average([]))             # AssertionError: no grades data

# Same check written with raise:
def average_raise(grades):
    if len(grades) == 0:
        raise ValueError("no grades data")
    return sum(grades) / len(grades)

# assert  -> "this must be true, if not I (the programmer) have a bug". Halts the program.
# raise   -> "the caller / user gave me bad data". The caller can catch it and recover.
# Rule of thumb: check user input with if + raise, check your own assumptions with assert.

# assert is also nice for checking OUTPUTS - it finds the bug where it happened
def circle_area_checked(r):
    check_radius(r)
    area = math.pi * r ** 2
    assert area > 0, "area must be positive"
    return area


############### 7 - Mini exercise ############
# Write safe_divide(a, b) that returns a / b.
#   - if a or b is not a number -> raise TypeError
#   - if b == 0 -> raise ValueError("cannot divide by zero")
# Then loop over [(6, 3), (1, 0), ("a", 2)] and print the result or the error message.

def safe_divide(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("both arguments must be numbers")
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b

for pair in [(6, 3), (1, 0), ("a", 2)]:
    try:
        print(safe_divide(pair[0], pair[1]))
    except (TypeError, ValueError) as e:      # one except for several types
        print("Error:", e)
# 2.0
# Error: cannot divide by zero
# Error: both arguments must be numbers
