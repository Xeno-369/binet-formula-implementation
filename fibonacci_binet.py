#usage de la formule de binet
from math import sqrt
number = -1
while number < 0 :
    while True :
        try : 
            number = int(input("Entrez une valeur : "))
            if number < 0 :
                print("Entrez un nombre positif")
            break
        except ValueError:
            print("saisie invalide")
print(f"les {number} premiers termes de la suite de fibonacci sont : \n")
for i in range(number+1):
    print(int(round((-1/sqrt(5))*(((1-sqrt(5))/2)**i) + (1/sqrt(5))*((1 + sqrt(5))/2)**i)))
