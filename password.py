import random
import string
def generate_password(min_Length, numbers=True, special_characters=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters
    if numbers:
        characters += digits
    if special_characters:
        characters += special

    pwd=""
    meets_criteria = False
    has_number = False
    has_special = False

    while not meets_criteria or len(pwd) < min_Length:
        new_char = random.choice(characters)
        pwd += new_char

        if new_char in digits:
            has_number = True
        if new_char in special:
            has_special = True
            meets_criteria = True
            if numbers:
                meets_criteria = has_number 
                if special_characters:
                    meets_criteria = meets_criteria and has_special
    
    return pwd
min_length = int(input("Enter the minimum length of the password: "))
has_numbers = input("Do you want numbers in the password? (yes/no): ").lower() == 'yes'
has_special_characters = input("Do you want special characters in the password? (yes/no): ").lower() == 'yes'
pwd = generate_password(min_length, has_numbers, has_special_characters)
print("Generated Password:", pwd)
