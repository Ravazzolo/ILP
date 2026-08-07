P, *p_gols=map(int, input().split())
C, *c_gols=map(int, input().split())
casa=0
fora=0
print(casa, fora)
for i in range(0,101):
    if i in p_gols:
        casa+=1
        print(casa, fora)
    if i in c_gols:
        fora+=1
        print(casa, fora)

