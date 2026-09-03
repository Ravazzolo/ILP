D=int(input())
parada=[0, 400, 800,1200, 1600, 2000]
menor_distancia=2000
for x in parada:
    distancia=abs(D-x)
    if distancia<menor_distancia:
        menor_distancia=distancia
print(menor_distancia)
    
