correct_pin = "0000"
max_attempts = 3
attempts = 0
login_successful = False

while attempts < max_attempts:
    print(f"Attempt {attempts + 1} of {max_attempts}")
    entered_pin = input("please enter your 4-digit PIN: ")

    if entered_pin == correct_pin:
        print("Access granted. Welcome!")
        login_successful = True
        break

    else:
        attempts += 1
        print("Incorrect PIN. Please try again.\n")
    
    if not login_successful and attempts == max_attempts:
        print("Dummy can't remember his PIN. Access denied.")
