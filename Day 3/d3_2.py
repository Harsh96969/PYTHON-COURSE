# Task-2
#--------
# update ATM - pin example
# create a pin_history.log file - append mode
# to track all user entries - validpin/invalidpin/pinblocked into pin_history.log
# file
# -----
import time

correct_pin = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    pin = input("Enter your ATM PIN: ")

    if pin == correct_pin:

        print("Valid PIN - Access Granted")

        with open("pin_history.log", "a") as f:
            f.write(time.ctime() + " : " + pin + " : VALIDPIN\n")

        break

    else:

        attempts = attempts + 1

        print("Invalid PIN")

        with open("pin_history.log", "a") as f:
            f.write(time.ctime() + " : " + pin + " : INVALIDPIN\n")

        if attempts == max_attempts:

            print("Your ATM PIN is blocked!")

            with open("pin_history.log", "a") as f:
                f.write(time.ctime() + " : PINBLOCKED\n")

        else:
            print("Attempts remaining:", max_attempts - attempts)