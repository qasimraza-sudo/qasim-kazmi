import string, secrets

chars = string.ascii_letters + string.digits + "@&(*^%$)"
length = 12
password = ''.join(secrets.choice(chars) for _ in range(length))
print("Your secure password:", password)
