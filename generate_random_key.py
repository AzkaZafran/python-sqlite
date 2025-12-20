import random
import string

def generate_random_key(length=16):
    characters = string.ascii_letters + string.digits
    random_key = ''.join(random.choices(characters, k=length))
    return random_key

def main():
    temp_key = generate_random_key(32)
    print(f"Generated random key: {temp_key}")

if __name__ == "__main__":
    main()