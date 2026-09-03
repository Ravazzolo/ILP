N,M= map(int, input().split())
matriz=[]
add_gotas=0
for i in range(N):
    linha=list(map(int, input().split()))
    matriz.append(linha)
opc_1=[]

for i in range(N):
    line=[]
    for j in range(M):
         if (i+j)%2==0:
            line.append(0)
         else:
             line.append(1)
    opc_1.append(line)
erros=0
erro_0=[]
erro_1=[]
for x in range(N):
    for y in range(M):
        if opc_1[x][y]!=matriz[x][y]%2:
            erros+=1
            erro_0.append([x,y])
        else:
            erro_1.append([x,y])

if erros<=(N*M)//2:
    add_gotas=erros
    for x,y in erro_0:
        matriz[x][y]+=1
    
else:
    add_gotas=(N*M)-erros
    for x,y in erro_1:
        matriz[x][y]+=1
print(add_gotas)
for i in range(N):
    for j in range(M):
        print(matriz[i][j], end=" ")
    print()