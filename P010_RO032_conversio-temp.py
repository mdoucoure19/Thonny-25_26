#P010_RO032_conversio-temp.py

t = float(input("temperatura = "))
print("Si vols la convenrsió a ºC = 1")
print ("Si vols la conversió a ºF = 2")
conversio = int(input("Prem 1 o 2 segons la conversió desitjada"))
if conversio == 1:
    resultat = (5/9)*(t-32)
    print("El resultat és = ", resultat)
    
else:
     conversio == 2
     resultat = 32 + (9*t/5)
     print("El resultat és = ", resultat)
    
