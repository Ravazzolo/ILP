#Percorra a lista e descubra o tamanho do maior trecho contíguo em que cada valor é maior que o anterior.
N=int(input())
lista=list(map(int, input().split())) 
maior_trecho=0
trecho=1
for i in range(1,len(lista)):
    if lista[i-1]<lista[i]:
        trecho+=1
    else:
        if maior_trecho<trecho:
            maior_trecho=trecho
        trecho=1
if trecho>maior_trecho:
    maior_trecho=trecho
print(maior_trecho)
    