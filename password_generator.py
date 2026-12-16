import string
import secrets



def generate_password(length=16):
    if length < 12:
        raise ValueError("Password length must be at least 12 characters.")

    characters = ( 
    string.ascii_letters + string.digits + string.punctuation)

    password = ''.join(secrets.choice(characters)
    for _ in range (length)
    )
    return password







if __name__ == "__main__":
    password = generate_password(24)
    print("Generated password: ", password)

