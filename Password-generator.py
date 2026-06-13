import random
import string
def password_generator():
    print("---🔏 HIGH SECURITY PASSWORD GENERATOR 🔏---")

    length = int(input("Enter the Desired Text password (eg. 8, 16)"))

    letters = string.ascii_letters
    digits  = string.digits
    symbols = string.punctuation

    all_characters = letters + digits + symbols
     
    if length < 4:
        print("❌ Security Warning: Password length should be at least 4 characters for basic safety!")
        return
    
    password_list = random.sample(all_characters, length)

    password = "".join(password_list)

    print("\n-------------------------------------------")
    print(f"🔒 YOUR SECURE PASSWORD GENERATED: {password}")
    print("-------------------------------------------")


password_generator()