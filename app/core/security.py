
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()

def hash_generator(password):
    
    

    password_hash = ph.hash(password)

    return password_hash

def verify_password(password_hash:str, password:str) -> bool:

    
    try: 
        return ph.verify(
            password,
            password_hash
        )
    except VerifyMismatchError:
        return False