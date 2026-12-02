# Created for: Introduction to Programming, Ariel University
# Exercise 7 - SOLUTIONS
# Topic: Exceptions and Assertions
#
# Every question is independent - run each block on its own.

############### Q1 ############
# Messy numbers 🧹
#
# sum_valid(items)  - sum of all the strings that can be converted to an int, skip the rest
#
# Question for thought:
#   Why is it better to write  except ValueError:  than just  except:  ?
#
# Answer: A bare except catches EVERY kind of error, including ones we didn't expect (a typo in
#   a variable name, for example) and hides them. With  except ValueError:  we only handle the
#   problem we planned for - "this string is not a number" - and any other bug still shows up.

def sum_valid(items):
    total = 0
    for item in items:
        try:
            total += int(item)      # crashes with ValueError if item is not a whole number
        except ValueError:
            pass                    # skip it and move on to the next item
    return total


print(sum_valid(["4", "10", "6"]))              # 20
print(sum_valid(["4", "hello", "10", "3.5"]))   # 14   ("3.5" is not a valid int either)
print(sum_valid(["a", "b"]))                    # 0
print(sum_valid([]))                            # 0


############### Q2 ############
# Temperature converter 🌡️
#
# a) check_temperature(c)        - TypeError if not a number, ValueError if below -273.15
# b) celsius_to_fahrenheit(c)    - checks, then returns c * 9 / 5 + 32
# c) a loop that prints the result or the error message for each value
#
# Question for thought:
#   Why is "hot" a TypeError and -300 a ValueError?
#
# Answer: "hot" is the wrong TYPE - a string is not a temperature at all.
#   -300 is the right type (a number) but the VALUE makes no sense - nothing can be colder
#   than absolute zero.

def check_temperature(c):
    if not isinstance(c, (int, float)):
        raise TypeError("temperature must be a number, got " + type(c).__name__)
    if c < -273.15:
        raise ValueError("temperature can't be below -273.15, got " + str(c))


def celsius_to_fahrenheit(c):
    check_temperature(c)            # if it raises, the next line never runs
    return c * 9 / 5 + 32


print(celsius_to_fahrenheit(100))   # 212.0
print(celsius_to_fahrenheit(0))     # 32.0

for value in [25, -300, "hot", 0, 37.5]:
    try:
        print(value, "->", celsius_to_fahrenheit(value))
    except TypeError as e:
        print(value, "-> type problem:", e)
    except ValueError as e:
        print(value, "-> value problem:", e)
# 25 -> 77.0
# -300 -> value problem: temperature can't be below -273.15, got -300
# hot -> type problem: temperature must be a number, got str
# 0 -> 32.0
# 37.5 -> 99.5


############### Q3 ############
# Grades 📝
#
# a) average(grades)       - average, with asserts: not empty, every grade between 0 and 100
# b) safe_average(grades)  - calls average; on AssertionError prints the message and returns 0.0
#
# Question for thought:
#   When should we use assert and when should we use  if ... raise ?
#
# Answer: assert checks things that MUST be true if our own code is correct - if one fails, there
#   is a bug and the program should stop right where it happened.
#   if ... raise is for bad data coming from outside (a user, a file, the caller of our function),
#   something that can happen in a correct program and that the caller may want to catch and handle.

def average(grades):
    assert len(grades) != 0, "no grades"
    for g in grades:
        assert 0 <= g <= 100, "grade out of range"
    return sum(grades) / len(grades)


def safe_average(grades):
    try:
        return average(grades)
    except AssertionError as e:     # e holds the message we wrote in the assert
        print(e)
        return 0.0


print(average([80, 90, 100]))       # 90.0
print(safe_average([80, 90, 100]))  # 90.0
print(safe_average([]))             # prints "no grades", then 0.0
print(safe_average([80, 150]))      # prints "grade out of range", then 0.0
# >> print(average([]))             # AssertionError: no grades
