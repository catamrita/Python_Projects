def calculate_love_score(name1, name2):
    T = 0
    R = 0
    U = 0
    E = 0
    
    L = 0
    O = 0
    V = 0
    E2 = 0
    
    for i in name1:
        print(f"{i}")
        if i == "T":
            T += 1
        elif i == "R":
            R += 1
        elif i == "U":
            U += 1
        elif i == "E":
            E += 1

    for i in name1:
        if i == "L":
            L += 1
        elif i == "O":
            O += 1
        elif i == "V":
            V += 1
        elif i == "E":
            E2 += 1
 
    for i in name2:
        if i == "T":
            T += 1
        elif i == "R":
            R += 1
        elif i == "U":
            U += 1
        elif i == "E":
            E += 1

    for i in name2:
        if i == "L":
            L += 1
        elif i == "O":
            O += 1
        elif i == "V":
            V += 1
        elif i == "E":
            E2 += 1     
        
    print(f"T occurs {T} times")   
    print(f"R occurs {R} time") 
    print(f"U occurs {U} times") 
    print(f"E occurs {E} times") 

    total1 = T + R + U + E
    print(f"Total = {total1}") 
    print(f"L occurs {L} times") 
    print(f"O occurs {O} times") 
    print(f"V occurs {V} times") 
    print(f"E occurs {E2} times") 
    total2 = L + O + V + E2
    print(f"Total = {total2}") 

    print(f"Love Score = {total1}{total2}") 


calculate_love_score("AMRITA", "ABHRANIL")