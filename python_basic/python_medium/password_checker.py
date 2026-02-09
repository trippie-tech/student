password = input("Enter a password: ")

if len(password) < 6:
    print("weak password")
elif any(char.isdigit() for char in password) and any(char.isupper() for char in password):
    print("strong password")
else:
    print("medium password")
