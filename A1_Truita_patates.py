#A1_Truita_patates.py

num_persones = 4
num_ous = 0
num_ceba = 0
num_sal = 0
num_patates= 0
ambceba: bool = True
ambsal: bool = True

num_patates = num_persones
if ambceba == True:
    num_ceba = 1
    print("Cebes = ", num_ceba)
    
if ambsal == True:
    num_sal = 1
    print(num_sal, "cullerada")
    
num_patates = num_persones + 1
num_ous = num_persones + 2
print("Per a fer una truita per a", num_persones, "persones necessitem")
print(" ", num_ous, "ous")
print(" ", num_patates, "patates")
#ingredientes acabat, ara comencem a cuinar!!!
print("Comencem a cuinar!")
for i in range(1, num_patates + 1):
    print ("Pela i talla les", num_patates, "patates")
    



    
