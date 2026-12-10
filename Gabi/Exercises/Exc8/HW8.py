# Created for: Introduction to Programming, Ariel University
# Exercise 8
# Topic: Classes and Objects, Special Methods, Inheritance
#
# Every question is independent - run each block on its own.
#
# General rules:
#   - Methods should RETURN their answer - not print it! (except where it says "print")
#   - Outside the class, use the methods - don't touch the attributes directly.
#   - Test your class with the examples below each question.

############### Q1 ############
# Bank account 🏦
#
# Write a class BankAccount:
#   a) __init__(self, owner) - saves the owner's name, starts the balance at 0,
#      and starts an empty list called history.
#      Every account gets a unique account number: 1001, 1002, 1003, ...
#      (use a CLASS variable as a counter).
#   b) deposit(self, amount) - adds amount to the balance.
#      If amount <= 0 -> raise a ValueError.
#      Adds the string "deposit 100" to history.
#   c) withdraw(self, amount) - takes amount from the balance.
#      If amount <= 0 or amount is bigger than the balance -> raise a ValueError.
#      Adds the string "withdraw 30" to history.
#   d) get_balance(self) and get_history(self) - getters.
#   e) transfer(self, other, amount) - moves amount from this account to the other account.
#      Hint: use the methods you already wrote!
#   f) __str__ - returns for example:  "Account 1001 | Dana | balance: 70"
#
# Examples:
#   a = BankAccount("Dana")
#   b = BankAccount("Yossi")
#   a.deposit(100)
#   a.withdraw(30)
#   print(a)                ->  Account 1001 | Dana | balance: 70
#   a.transfer(b, 50)
#   print(a.get_balance())  ->  20
#   print(b)                ->  Account 1002 | Yossi | balance: 50
#   print(a.get_history())  ->  ['deposit 100', 'withdraw 30', 'withdraw 50']
#   a.withdraw(500)         ->  ValueError
#
# Question for thought (answer in a comment):
#   Someone writes  a.balance = 1000000  outside the class. Python allows it.
#   Why is it still a bad idea? What does it break?

# Write your code here


############### Q2 ############
# Time ⏰
#
# Write a class Time that represents a time of day (hours and minutes).
#   a) __init__(self, hours, minutes) - if minutes is 60 or more, carry it into the hours,
#      and if hours is 24 or more, wrap around (25:00 -> 01:00).
#      Hint: it's easiest to keep ONE number inside: the total minutes since midnight.
#   b) get_hours(self) and get_minutes(self)
#   c) __str__ - always two digits:  "09:05"   (hint: str(5).zfill(2) -> "05")
#   d) __add__(self, other) - adds two Time objects and RETURNS a new Time.
#   e) __eq__(self, other) and __lt__(self, other) - compare two times.
#   f) minutes_until(self, other) - RETURNS how many minutes from self until other
#      (if other is earlier, it means the next day).
#
# Examples:
#   t1 = Time(9, 5)
#   t2 = Time(1, 70)
#   print(t1)                       ->  09:05
#   print(t2)                       ->  02:10
#   print(t1 + t2)                  ->  11:15
#   print(Time(23, 30) + Time(1, 0))->  00:30
#   print(t2 < t1)                  ->  True
#   print(Time(2, 10) == t2)        ->  True
#   print(t1.minutes_until(Time(10, 0)))   ->  55
#   print(Time(23, 0).minutes_until(Time(1, 0)))  ->  120
#
#   Because you wrote __lt__, this works too:
#   times = [Time(14, 0), Time(8, 30), Time(12, 15)]
#   for t in sorted(times):
#       print(t)                    ->  08:30  12:15  14:00
#
# Question for thought (answer in a comment):
#   What would  print(Time(2, 10) == t2)  print if you did NOT write __eq__? Why?

# Write your code here


############### Q3 ############
# Battle game ⚔️  (inheritance)
#
# a) Write a class Character:
#      __init__(self, name, hp, power)  - hp = health points
#      is_alive(self)          - RETURNS True if hp > 0
#      take_damage(self, dmg)  - lowers hp by dmg (hp can't go below 0)
#      attack(self, other)     - other takes damage equal to self.power
#      __str__                 - "Gandalf [hp: 30]"
#
# b) Write a class Warrior(Character):
#      __init__(self, name, hp, power, armor) - also saves armor
#      take_damage(self, dmg)  - override: the damage is lowered by armor
#                                (but never below 1)
#      Use Character's version inside yours - don't copy code!
#
# c) Write a class Mage(Character):
#      __init__(self, name, hp, power, mana) - also saves mana
#      attack(self, other)     - override: if mana >= 10, use 10 mana and deal DOUBLE power.
#                                Otherwise, a normal attack (use Character's attack).
#
# d) Write a function fight(c1, c2) (outside the classes) that makes them attack each other
#    in turns (c1 starts) until one of them dies, printing both after every attack.
#    It RETURNS the name of the winner.
#
# Examples:
#   w = Warrior("Conan", 40, 8, 3)
#   m = Mage("Merlin", 30, 6, 20)
#   m.attack(w)        # 12 damage - 3 armor = 9
#   print(w)           ->  Conan [hp: 31]
#   w.attack(m)
#   print(m)           ->  Merlin [hp: 22]
#   print(fight(Warrior("Conan", 40, 8, 3), Mage("Merlin", 30, 6, 20)))  ->  Conan
#
# Question for thought (answer in a comment):
#   In fight() you call c1.attack(c2) without checking whether c1 is a Warrior or a Mage.
#   How does Python know which attack() / take_damage() to run?

# Write your code here