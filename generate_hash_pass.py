import bcrypt

def hash_password(password: str) -> bytes:
    # bcrypt works with bytes
    salt = bcrypt.gensalt()
    print(salt.decode('utf-8'))
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed

def main():
    print(hash_password('admin123').decode('utf-8'))

if __name__ == "__main__":
    main()