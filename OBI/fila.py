N=int(input())
fila=list(map(int, input().split()))
escondidos=0
maior=-1
for i in range(1,N+1):
    if fila[-i]>maior:
        maior=fila[-i]
    else:
        escondidos+=1

print(escondidos)



