# Password Strength Checker

print("======= PASSWORD CHECKER =======")

password= input("Enter your password: ")

if len(password) < 6:
    print("Weak password")
    print("Your password is too short")

elif len(password)<8:
    print("Moderate password")
    print("Try using at least 8 characters")

elif password.isdigit():
    print("Weak password!")
    print("Avoid using numbers only")

else:
    print("Good password!")
    print("Your password passes the basic checks")

    print("======================================")