#Encontre o segundo maior valor diferente da lista. Se todos os valores forem iguais, imprima NÃO EXISTE.
N=int(input())
lista=list(map(int, input().split()))
lista.sort()
repetições=1
for i in range(1,len(lista)):
    if lista[-1]==lista[-1-i]:
        repetições+=1
if repetições==len(lista):
    print("NÃO EXISTE")
else:
    print(lista[-1-repetições])
#lista[-1] pega o ultimo indice da lista

