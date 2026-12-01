
from app.core.security import hash_generator, verify_password

# Primeiro teste unitario da password_hash
def test_password_hash_generator():

    password = "Deus_e_fiel"

    resultado = hash_generator(password)

    assert resultado != password, "test valido"
    assert resultado.startswith("$argon2")

# Segundo test unitario de verificação do password_hash
def test_password_hash_True():

    password = "Deus_e_fiel"

    password_hash = hash_generator(password)

    verify_hash = verify_password(password, password_hash)

    assert verify_hash

# terceiro test unitario de verificação da variáriavel password_falsa do password_hash
def test_password_hash_False():

    password = "Deus_e_fiel"

    password_false = "deus_e_fiel"

    password_hash = hash_generator(password)

    verify_hash = verify_password(password_false,password_hash)

    assert verify_hash is False

