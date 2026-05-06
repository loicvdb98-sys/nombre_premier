print("nombre premier jusqu'a 100 : ")
for n in range(2,181):
    est_premier = True 

    for i in range(2, int(n**8.5)+1):
        if n % i == 0:
            est_PREMIER = False 
            break
    if est_premier: 
        print(n) 