import random
menor, maior=map(int,input().split())
numero_magico=random.randint(menor,maior)
participantes=int(input("digite os números de participantes"))
lista=[]
for h in range(menor,maior+1):
    lista.append(h)


dicionario={}
for i in range(participantes):
   nome=input(f"digite o nome do {i+1}° participante")
   if nome not in dicionario:
       dicionario[nome]=[]
for x in dicionario:
    chute=int(input(f"{x} dê seu chute: "))
    if chute!=numero_magico:
        if chute<numero_magico:
            lista=lista[chute,maior]
        if chute>numero_magico:
            lista=lista[menor, chute]
            

        
    
    

