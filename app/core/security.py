
from argon2 import PasswordHasher

def hash_generator(password):
    
    ph = PasswordHasher()

    password_hash = ph.hash(password)

    return password_hash