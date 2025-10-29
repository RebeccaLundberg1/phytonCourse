from collections import deque
# Deque fungerar som ett kösystem, enkelt att lägga till uppgifter längst bak i
# listan och enkelt att plocka ut det längst fram. 

def add_assignment():
    while True:
        choice = input("1. akut\n"
                       "2. övrigt\n"
                       "Välj alternativ: ").strip().lower()

        match choice:
            case "1":
                urgent_assignments.append(input("Ärende: "))
                return
            case "2":
                regular_assignments.append(input("Ärende: "))
                return
            case _:
                print(f"{choice} är inte ett gilltigt menyval")


def solve_assignment():
    if not urgent_assignments and not regular_assignments:
        print("Det finns inga uppgifter att utföra.")
        return
    
    if urgent_assignments:
        assignment = urgent_assignments.popleft()
    else:
        assignment = regular_assignments.popleft()

    print(f"Uppgift {assignment} är nu gjord")


regular_assignments = deque()
urgent_assignments = deque()

while True:
    print(f"Akuta ärenden som väntar: {len(urgent_assignments)}")
    print(f"Övriga ärenden som väntar: {len(regular_assignments)}")
    print()
    user_choice = input("1. Lägg till uppgift\n"
                        "2. Lös en uppgift\n"
                        "3. Avsluta\n"
                        "Menyval: ")

    match user_choice:
        case "1":
            add_assignment()
        case "2":
            solve_assignment()
            print()
        case "3":
            exit()
        case _:
            print(f"{user_choice} är inte ett gilltigt menyval")

        