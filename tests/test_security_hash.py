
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

# Quarto test unitario de comparação entro dois hashs do mesmo password
def test_different_hash():

    password = "Deus_forte_e_fiel"

    password_hash_one = hash_generator(password)
    password_hash_two = hash_generator(password)

    verify_hash_one = verify_password(password,password_hash_one)
    verify_hash_two = verify_password(password,password_hash_two)

    assert password_hash_one != password_hash_two, "hash diferentes"