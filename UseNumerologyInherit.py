# Name: Jaman Potter
# Initials: JHP
# Assignment: Numerology Inheritance
# Reflection: What did you like?
# I enjoyed learning how inheritance works in Python.
# What did you struggle with?
# Understanding how to use properties and decorators correctly.
# How do decorators help?
# Decorators help make Python code easier to use and organize.
# Two things I learned:
# 1. Inheritance allows one class to use features from another.
# 2. @property allows methods to be accessed like attributes.

# JHP - Import Numerology Class
from NumerologyLifePathDetails import NumerologyLifePathDetails

# JHP - Get User Information
sNameJHP = input("Enter your full name: ").strip()
sBirthdateJHP = input("Enter your birthday (mm-dd-yyyy): ").strip()

# JHP - Check Name
while not sNameJHP:
    print("Please enter your name.")
    sNameJHP = input("Enter your full name: ").strip()

# JHP - Check Birthday
from datetime import datetime

while True:
    try:
        datetime.strptime(sBirthdateJHP, "%m-%d-%Y")
        break
    except ValueError:
        print("Please enter a valid birthday.")
        sBirthdateJHP = input("Enter your birthday (mm-dd-yyyy): ").strip()

# JHP - Display Information
print("\nNumerology Information")
print("----------------------")
print("Name:", sNameJHP)
print("Birthday:", sBirthdateJHP)
# JHP - Create Numerology Object
person_JHP = NumerologyLifePathDetails(sNameJHP, sBirthdateJHP)

# JHP - Display Numerology Results
print("\n" + str(person_JHP))
print("Life Path Description:", person_JHP.LifePathDescription)
