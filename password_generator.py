import random
import string

def generate_password():
    print("--- SoftGrowTech Password Generator ---")
    
    try:
        # User input for length
        length = int(input("Enter password length: "))
        
        if length < 4:
            print("Error: Minimum length is 4 characters.")
            return

        # Combining required character sets
        chars = string.ascii_letters + string.digits + string.punctuation
        
        # Generating random password
        password = "".join(random.sample(chars, length))
        
        # Displaying result
        print(f"Generated Password: {password}")

    except ValueError:
        print("Error: Please enter a valid number.")

if __name__ == "__main__":
    generate_password()