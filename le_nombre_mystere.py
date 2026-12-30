nmbre_mys = 37 
essai = 0 
i = 0 
while essai != 37 : 
    essai = int(input("Ton nombre :"))
    if essai < nmbre_mys : 
        print("trop petit ! ")
    if essai > nmbre_mys: 
        print("trop grand !")
    i = i + 1
print(f"bravo , trouvé en {i} essai")      