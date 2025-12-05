import MyMoodul


def menu():
    """Kasutajaliides menüü valikutega."""
    print("Valige tegevus:")
    print("1. Registreeri")
    print("2. Logi sisse")
    print("3. Muuda parooli")
    print("4. Taasta parool")
    print("5. Välju")
    
    choice = input("valik: ")
    
    if choice == "1":
        username = input("Sisestage kasutajanimi: ") 
        password = input("Sisestage parool: ")
        print(MyMoodul.register(username, password))
    
    elif choice == "2":
        username = input("Sisestage kasutajanimi: ")
        password = input("Sisestage parool: ")
        print(MyMoodul.login(username, password))
    
    elif choice == "3":
        username = input("Sisestage kasutajanimi: ")
        old_password = input("Sisestage vana parool: ")
        new_password = input("Sisestage uus parool: ")
        print(MyMoodul.change_password(username, old_password, new_password))
    
    elif choice == "4":
        username = input("Sisestage kasutajanimi: ")
        print(MyMoodul.reset_password(username))
    
    elif choice == "5":
        print("Kavatsed programmist väljumist...")
        return False
    else:
        print("Vale palun proovige uuesti.")
    
    return True

if __name__ == "__main__":
    while menu():
        pass
