# objetivo é encontrar o maior segmento contíguo em que cada elemento seja maior ou igual ao anterior.
N=int(input())
lista=list(map(int, input().split())) 
maior_trecho=0
trecho=1
for i in range(1,len(lista)):
    if lista[i-1]<=lista[i]:
        trecho+=1
    else:
        if maior_trecho<trecho:
            maior_trecho=trecho
        trecho=1
if trecho>maior_trecho:
    maior_trecho=trecho
print(maior_trecho)
