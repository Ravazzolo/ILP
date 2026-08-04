# Dado um inteiro K, cada valor pode aparecer no máximo K vezes na lista de saída. 
N,K=map(int, input().split())
lista=list(map(int, input().split())) 
nova_lista=[]
contagem={}
for i in lista:
    if i in contagem:
            contagem[i]+=1
    else:
        contagem[i]=1
    if contagem[i]<=K:
        nova_lista.append(i)
print(*nova_lista)




