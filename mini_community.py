def register_new_user(users):
    email = input("Ange epost: ").strip().lower()
    if email in users:
        print("Fel, användare redan skapad")
        return

    password = input("Ange lösenord: ")
    users[email] = password


def login(users):
    email = input("Ange epost: ").strip().lower()
    if not email in users:
        print("Fel, användaren är inte registrerad")
        return

    for attempt in range(3):        
        password = input("Ange lösenord: ")
        if users[email] == password:
            print("Inloggning lyckades!")
            return
        else: 
            print("Fel lösenord", end= ", ")
            if attempt < 2:
                print(f"försök igen, {2 - attempt} försök kvar")
        
    print("dina försök är slut")


def remove_user(users):
    email = input("Ange epost för den användare du vill ta bort: ").strip().lower()
    if not email in users:
        print("Fel, användaren är inte registrerad")
        return
    
    users.pop(email)
    print(f"{email} togs bort från listan")
    

users = {}
while True: 
    print(
        "1. Registrera ny användare\n"
        "2. Logga in\n"
        "3. Ta bort användare\n"
        "q. Avsluta")

    meny_choice = input("- Ange menyval -> ")
    
    if meny_choice == "1":
        register_new_user(users)
        print(users)
    elif meny_choice == "2":
        login(users)
        print()
    elif meny_choice == "3":
        remove_user(users)
        print()
    elif meny_choice.lower() == "q":
        print("Program avslutas")
        exit()
    else:
        print("Error, menyval existerar inte.")