#P008_RO035_bacteris.py

Quantitatinicial = int(input("Quantitat inicial = "))
Quantitatmaxima = int(input("Quantitat màxima = "))

dia = 0

while Quantitatinicial <= Quantitatmaxima:
    Quantitatinicial = Quantitatinicial * 2
    dia += 1

print("Dies =", dia)
print("Quantitat =", Quantitatinicial) 