# P005_RO025_repte.py
# resultat dels reptes assolits a la màteria
from math import*
examen = int(input("Examen sobre 100 punts: "))
Treball = int(input("Tasca sobre 10 punts: "))
Tasca1 = int(input("Resultat tasca 1 sobre 10: "))
Tasca2 = int(input("Resultat tasca 2 sobre 10: "))
Tasca3 = int(input("Resultat tasca 3 sobre 10: "))
Mitjatasques = ((Tasca1 + Tasca2 + Tasca3)/3)
print("Mitja tasques = ", Mitjatasques)
Notafinal = 0.2*Mitjatasques*10 + Treball*0.1 + examen*0.7
print("Nota final sobre 100 = ", Notafinal)
