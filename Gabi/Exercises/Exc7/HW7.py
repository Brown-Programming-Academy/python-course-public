# Created for: Introduction to Programming, Ariel University
# Exercise 7
# Topic: Exceptions and Assertions
#
# Every question is independent - run each block on its own.
#
# General rules:
#   - Functions should RETURN their answer - not print it!
#     (Printing is done outside the function, by the code that calls it.)
#   - Don't use a bare  except:  - always say which exception you are catching.

############### Q1 ############
# Messy numbers 🧹
#
# Write a function sum_valid(items) that gets a list of strings and RETURNS the sum of all
# the items that can be converted to an int. Items that can't be converted are skipped.
# Use try / except.
#
# Examples:
#   sum_valid(["4", "10", "6"])             ->  20
#   sum_valid(["4", "hello", "10", "3.5"])  ->  14
#   sum_valid(["a", "b"])                   ->  0
#   sum_valid([])                           ->  0
#
# Question for thought (answer in a comment):
#   Why is it better to write  except ValueError:  than just  except:  ?

# Write your code here


############### Q2 ############
# Temperature converter 🌡️
#
# a) Write a helper function check_temperature(c) that checks a temperature in Celsius:
#      - if c is not an int or a float -> raise a TypeError
#      - if c is below -273.15 (absolute zero) -> raise a ValueError
#    Both with a message that explains what went wrong. If everything is fine it does nothing.
#
# b) Write a function celsius_to_fahrenheit(c) that first calls check_temperature(c)
#    and then RETURNS  c * 9 / 5 + 32.
#
# c) Write code (outside the functions) that goes over the list  [25, -300, "hot", 0, 37.5]
#    and for each value prints either the result or the error message.
#    Use try / except with a separate except for each type of error.
#
# Examples:
#   celsius_to_fahrenheit(100)    ->  212.0
#   celsius_to_fahrenheit(0)      ->  32.0
#   celsius_to_fahrenheit(-300)   ->  ValueError
#   celsius_to_fahrenheit("hot")  ->  TypeError
#
# Question for thought (answer in a comment):
#   Why is "hot" a TypeError and -300 a ValueError?

# Write your code here


############### Q3 ############
# Grades 📝
#
# a) Write a function average(grades) that gets a list of grades and RETURNS their average.
#    Use assert to check that:
#      - the list is not empty
#      - every grade is between 0 and 100
#    Each assert should have a message.
#
# b) Write a function safe_average(grades) that calls average(grades) and RETURNS the result.
#    If average raised an AssertionError, safe_average should print the error message
#    and RETURN 0.0 instead.
#
# Examples:
#   average([80, 90, 100])       ->  90.0
#   average([])                  ->  AssertionError: no grades
#   average([80, 150])           ->  AssertionError: grade out of range
#   safe_average([80, 90, 100])  ->  90.0
#   safe_average([])             ->  prints "no grades" and returns 0.0
#
# Question for thought (answer in a comment):
#   When should we use assert and when should we use  if ... raise ?

# Write your code here
