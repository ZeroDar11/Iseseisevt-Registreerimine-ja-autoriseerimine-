usernames = []
passwords = []

def register(username, password):
    if username in usernames:
        return "Kasutajanimi on juba olemas"
    usernames.append(username)
    passwords.append(password)
    return "Kasutaja on registreeritud."

def login(username, password):
    if username in usernames:
        index = usernames.index(username)
        if passwords[index] == password:
            return f"Tere tulemast, {username}!"
        else:
            return "Vale parool"
    return "Kasutaja selle nimega pole olemas"

def change_password(username, old_password, new_password):
    if username in usernames:
        index = usernames.index(username)
        if passwords[index] == old_password:
            passwords[index] = new_password
            return "Parool on muudetud."
        else:
            return "Vale vana parool proovige uuest"
    return "Kasutajat ei leitud"

def reset_password(username):
    if username in usernames:
        import random
        new_password = str(random.randint(1000, 9999))
        index = usernames.index(username)
        passwords[index] = new_password
        return f"Parool on taastatud. Uus parool on: {new_password}"
    return "Kasutajat ei leitud"
