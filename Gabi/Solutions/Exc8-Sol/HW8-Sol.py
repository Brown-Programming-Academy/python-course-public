# Created for: Introduction to Programming, Ariel University
# Exercise 8 - Solutions
# Topic: Classes and Objects, Special Methods, Inheritance

############### Q1 ############
class BankAccount:
    next_number = 1001                      # class variable - shared by all accounts

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
        self.history = []
        self.number = BankAccount.next_number
        BankAccount.next_number += 1

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount
        self.history.append("deposit " + str(amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("not enough money in the account")
        self.balance -= amount
        self.history.append("withdraw " + str(amount))

    def get_balance(self):
        return self.balance

    def get_history(self):
        return self.history

    def transfer(self, other, amount):
        self.withdraw(amount)               # if this raises, the deposit never happens - good!
        other.deposit(amount)

    def __str__(self):
        return "Account " + str(self.number) + " | " + self.owner + " | balance: " + str(self.balance)


a = BankAccount("Dana")
b = BankAccount("Yossi")
a.deposit(100)
a.withdraw(30)
print(a)                                    # Account 1001 | Dana | balance: 70
a.transfer(b, 50)
print(a.get_balance())                      # 20
print(b)                                    # Account 1002 | Yossi | balance: 50
print(a.get_history())                      # ['deposit 100', 'withdraw 30', 'withdraw 50']
try:
    a.withdraw(500)
except ValueError as e:
    print("Error:", e)                      # Error: not enough money in the account

# Question for thought:
#   a.balance = 1000000 skips all the checks in deposit/withdraw, and nothing is written
#   to history - so the balance and the history don't match anymore. The object is now
#   in a state that the class promised could never happen.


############### Q2 ############
class Time:
    def __init__(self, hours, minutes):
        self.total = (hours * 60 + minutes) % (24 * 60)    # minutes since midnight

    def get_hours(self):
        return self.total // 60

    def get_minutes(self):
        return self.total % 60

    def __str__(self):
        return str(self.get_hours()).zfill(2) + ":" + str(self.get_minutes()).zfill(2)

    def __add__(self, other):
        return Time(0, self.total + other.total)           # __init__ does the wrap-around

    def __eq__(self, other):
        return self.total == other.total

    def __lt__(self, other):
        return self.total < other.total

    def minutes_until(self, other):
        return (other.total - self.total) % (24 * 60)


t1 = Time(9, 5)
t2 = Time(1, 70)
print(t1)                                   # 09:05
print(t2)                                   # 02:10
print(t1 + t2)                              # 11:15
print(Time(23, 30) + Time(1, 0))            # 00:30
print(t2 < t1)                              # True
print(Time(2, 10) == t2)                    # True
print(t1.minutes_until(Time(10, 0)))        # 55
print(Time(23, 0).minutes_until(Time(1, 0)))    # 120

times = [Time(14, 0), Time(8, 30), Time(12, 15)]
for t in sorted(times):
    print(t)                                # 08:30  12:15  14:00

# Question for thought:
#   Without __eq__, == checks whether both names point to the SAME object in memory.
#   Time(2, 10) is a new object, different from t2, so it would print False.


############### Q3 ############
class Character:
    def __init__(self, name, hp, power):
        self.name = name
        self.hp = hp
        self.power = power

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, dmg):
        self.hp = max(0, self.hp - dmg)

    def attack(self, other):
        other.take_damage(self.power)

    def __str__(self):
        return self.name + " [hp: " + str(self.hp) + "]"


class Warrior(Character):
    def __init__(self, name, hp, power, armor):
        Character.__init__(self, name, hp, power)
        self.armor = armor

    def take_damage(self, dmg):
        Character.take_damage(self, max(1, dmg - self.armor))


class Mage(Character):
    def __init__(self, name, hp, power, mana):
        Character.__init__(self, name, hp, power)
        self.mana = mana

    def attack(self, other):
        if self.mana >= 10:
            self.mana -= 10
            other.take_damage(self.power * 2)
        else:
            Character.attack(self, other)


def fight(c1, c2):
    attacker, defender = c1, c2
    while c1.is_alive() and c2.is_alive():
        attacker.attack(defender)
        print(c1, "|", c2)
        attacker, defender = defender, attacker    # switch turns
    if c1.is_alive():
        return c1.name
    return c2.name


w = Warrior("Conan", 40, 8, 3)
m = Mage("Merlin", 30, 6, 20)
m.attack(w)
print(w)                                    # Conan [hp: 31]
w.attack(m)
print(m)                                    # Merlin [hp: 22]

print(fight(Warrior("Conan", 40, 8, 3), Mage("Merlin", 30, 6, 20)))
# Conan [hp: 40] | Merlin [hp: 22]
# Conan [hp: 31] | Merlin [hp: 22]
# Conan [hp: 31] | Merlin [hp: 14]
# Conan [hp: 22] | Merlin [hp: 14]
# Conan [hp: 22] | Merlin [hp: 6]
# Conan [hp: 19] | Merlin [hp: 6]
# Conan [hp: 19] | Merlin [hp: 0]
# Conan

# Question for thought:
#   Python looks at the TYPE of the object at run time. c2.take_damage(...) looks for
#   take_damage in c2's own class first (Warrior), and only if it's not there goes up to
#   the parent (Character). So each object uses its own version automatically.
