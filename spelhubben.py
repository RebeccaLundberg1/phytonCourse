import heapq
# min_heap sparar alltid det lägsta numret i listan i index 0 vilket innebär att nya 
# värden bara behöver jämföras med ett index för att veta om poängen är hög nog att
# komma med på toplistan.

num_top_list = 5
min_heap = []
while True:
    user_name = input("Spelarens namn (eller 'q' för att avsluta): ")
    if user_name.lower() == "q":
        break

    try:
        point = int(input("Ange poäng: "))
    except:
        print("Poängen måste anges som ett heltal")
        continue

    if len(min_heap) < num_top_list:
        heapq.heappush(min_heap, (point, user_name))
    else:
        if point > min_heap[0][0]:
            heapq.heappop(min_heap)
            heapq.heappush(min_heap, (point, user_name))
    
    point_row_before = None
    rank = 0
    for i, (point, user) in enumerate(sorted(min_heap, reverse=True), start=1):
        if point == point_row_before:
            print(f"{rank}. {user} {point} poäng")
        else:
            print(f"{i}. {user} {point} poäng")
            point_row_before = point
            rank = i
        
    print()