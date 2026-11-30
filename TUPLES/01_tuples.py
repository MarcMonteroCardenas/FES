# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("barcelona","girona ","tarragona","lleida","vic")
print(ciutats[1] + ciutats[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
enters = (1,2,5,5,7,6,9,2,8,5,6,9,3,5,3,8,6,7,6,7,6,7,6,7)
i=0
for tres in enters:
    if tres == 3:
        i+=1
print (i)

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def funcio_tupla(la_meva_tupla):
    tupla = list(la_meva_tupla)
    tupla.sort()
    return tupla

llista_mod = funcio_tupla(enters)
print(llista_mod)
