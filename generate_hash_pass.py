import bcrypt

def hash_password(password: str) -> bytes:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed

def main():
    new_pass = input("Masukkan password baru: ")
    hashed = hash_password('admin123').decode('utf-8')
    print(f"Plain text password: {new_pass}")
    print(f"Hashed password: {hashed}")

if __name__ == "__main__":
    main()