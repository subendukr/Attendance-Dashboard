import bcrypt
from getpass import getpass

password = getpass("Enter password: ")

hashed_password = bcrypt.hashpw(
    password.encode("utf-8"),
    bcrypt.gensalt()
)

print(hashed_password.decode("utf-8"))