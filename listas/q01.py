#A moda é o valor que mais aparece na lista. Se houver empate entre dois ou mais valores, escolha o menor deles.
N=int(input())
lista=list(map(int, input().split()))
mais_x=0
for i in range(len(lista)):
    vezes=0
    for item in lista:
        if lista[i]==item:
            vezes+=1
    if vezes>mais_x:
        mais_x=vezes
        moda=lista[i]
    elif vezes==mais_x:
        moda=min(moda,lista[i])
print(moda)

            





