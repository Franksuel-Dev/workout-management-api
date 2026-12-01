
from app.core.security import hash_generator, verify_password

# Primeiro teste unitario da password_hash
def test_password_hash_generator():

    password = "Deus_e_fiel"

    resultado = hash_generator(password)

    assert resultado != password, "test valido"
    assert resultado.startswith("$argon2")

