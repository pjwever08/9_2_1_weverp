"""
Course Number: ENGR 13100

Description:
    This program takes pressure and temperature inputs and determines if an alarm or warning should be triggered.

Assignment Information:
    Assignment:     9.2.1
    Author:         Paul Wever, weverp@purdue.edu
    Section:        215
    Team:           06 

"""

def main():
    pressure = float(input("Enter the pressure in psi: "))
    temperature = float(input("Enter the temperature in °C: "))
    if pressure > 300 or (pressure > 250 and temperature > 80):
      print(f"EVENT: ALARM | pressure={pressure}, temperature={temperature}")
    elif pressure > 200 or (pressure > 150 and temperature > 60):
      print(f"EVENT: WARNING | pressure={pressure}, temperature={temperature}")


if __name__ == "__main__":
    main()
