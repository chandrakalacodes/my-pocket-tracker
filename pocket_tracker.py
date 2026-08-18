# =====================================================================================
# MY POCKET TRACKER
# THIS IS MY OWN EXAMPLE TO CREATE
# ======================================================================================
name = input("Enter your name:")
money = int(input("Money i had:"))

breakfast = int(input("Breakfast cost:"))
lunch = int(input("Lunch cost:"))
snacks = int(input("Snacks cost:"))
dinner = int(input("Dinner cost:"))

total = breakfast+lunch+snacks+dinner
percentage = (total / money) * 100
print("\n")

print("-------------------------------------------------------")
print("                  POCKET TRACKER")
print("-------------------------------------------------------")

print("Name            :" , name)
print("Money i had     :", money)
print("Money i spent   :", total)
print("Money left      :", money - total)
print("percentage used :" , percentage)


"""
OUTPUT:
Enter your name:chandu
Money i had:500
Breakfast cost:50
Lunch cost:100
Snacks cost:50
Dinner cost:100


-------------------------------------------------------
                  POCKET TRACKER
-------------------------------------------------------
Name            : chandu
Money i had     : 500
Money i spent   : 300
Money left      : 200
percentage used : 60.0
"""