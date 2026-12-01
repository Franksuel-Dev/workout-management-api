
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

def hash_generator(password):
    
    ph = PasswordHasher()

    password_hash = ph.hash(password)

    return password_hash

def verify_password(password:str, password_hash:str) -> bool:

    ph = PasswordHasher()
    try: 
        return ph.verify(
            password,
            password_hash
        )
    except VerifyMismatchError:
        return False