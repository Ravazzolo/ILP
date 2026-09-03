N,T=map(int, input().split())
tipos=list(map(int, input().split()))
precos=list(map(int, input().split()))
C=int(input())
decisao=list(map(int, input().split()))

estoque={}
for x in range(N):
    if tipos[x] not in estoque:
        estoque[tipos[x]]=[]
    estoque[tipos[x]].append(precos[x])
for tipo in estoque:
    estoque[tipo].sort()
estoque_demanda={}
for demanda in decisao:
    if demanda not in estoque_demanda:
        estoque_demanda[demanda]=0
    estoque_demanda[demanda]+=1
lista0=[]
lista1=[]
for x in estoque:
    demanda=estoque_demanda.get(x,0)
    lista1.extend(estoque[x][0:demanda])
    del estoque[x][0:demanda]
    lista0.extend(estoque[x])
total=sum(lista1)
for x in range(estoque_demanda.get(0,0)):
    menor=min(lista0)
    total+=menor
    lista0.remove(menor)
print(total)

    