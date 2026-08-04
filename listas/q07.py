# Entre todas as sublistas contíguas possíveis, encontre a que possui a maior soma total. Seu programa deve imprimir apenas esse valor máximo.
N=int(input())
lista=list(map(int, input().split()))
soma=lista[0]
for i in range(len(lista)):
    soma_atual=[]
    for x in range(i,len(lista)):
        soma_atual=sum(lista[i:x+1])
        if soma<soma_atual:
            soma=soma_atual
print(soma)

