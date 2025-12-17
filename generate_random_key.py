import random
import string

def generate_random_key(length=16):
    """
    Generates a general-purpose pseudo-random key.
    The key contains uppercase, lowercase letters, and digits.
    """
    characters = string.ascii_letters + string.digits
    # random.choice() or random.choices() can be used for general randomness
    random_key = ''.join(random.choices(characters, k=length))
    return random_key

# Example usage:
temp_key = generate_random_key(32)
print(f"Generated random key: {temp_key}")