#P006_RO27_descompte.py

preu = float(input("Preu = "))
numero_articles = float(input("Número d'articles = "))

if numero_articles > 4:
    preu = 0.9 * preu
total = numero_articles * preu
print ("Preu total = ", total)