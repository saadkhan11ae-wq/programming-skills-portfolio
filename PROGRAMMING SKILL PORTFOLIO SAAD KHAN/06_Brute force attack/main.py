correct_password = "12345"
attempts_allowed = 5
attempts_taken = 0

while attempts_taken < attempts_allowed:
    user_input = input("Enter the password: ")
    attempts_taken += 1
    
    if user_input == correct_password:
        print("Access Granted. Welcome!")
        break
    else:
        remaining = attempts_allowed - attempts_taken
        if remaining > 0:
            print(f"Incorrect password. You have {remaining} attempts left.")
        else:
            print("Access Denied. The authorities have been alerted!")