#P007_RO030_sou-obrer.py
hores_treballades = int(input("Hores treballades = "))
preu_hora = int(input("Preu hora = "))
reduccions = int(input("Reduccions = "))

if hores_treballades <= 40:
    sou_setmanal = preu_hora * hores_treballades - reduccions
else:
    sou_setmanal = (40 * preu_hora) + ((hores_treballades - 40) * preu_hora * 1.5) - reduccions

print("Sou setmanal =", sou_setmanal)