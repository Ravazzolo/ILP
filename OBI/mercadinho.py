N=int(input())
fila=list(map(int, input().split()))
segundos=0
ultimo_idoso=0
for i in range(N):
    if fila[i]>=60:
        ultimo_idoso=i
for x in fila[0:ultimo_idoso]:
    if x<60:
        segundos+=1
print(segundos)
    



    
