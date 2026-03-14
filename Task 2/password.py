import random
import string

def generate_password():
    print("=== Password Generator ===")

    try:
        length = int(input("Enter desired password length (e.g., 8, 12, 16): "))
        if length < 4:
            print("⚠️ Password length should be at least 4 for good security.")
            return
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        return

  
    char_pool = string.ascii_letters + string.digits + string.punctuation

    
    password = ''.join(random.choice(char_pool) for _ in range(length))

    print("\n🔐 Generated Password:")
    print(password)



generate_password()
