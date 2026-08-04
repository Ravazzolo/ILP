# Verifique se existem dois elementos diferentes da lista cuja soma seja exatamente S
N,S=map(int, input().split())
lista=list(map(int, input().split())) 
for i in range(len(lista)):
    for x in range(i+1,len(lista)):
        if lista[i]+lista[x]==S:
            print("SIM")
            exit()
print("NÃO")
# range(i+1,len(lista)) faz com que não tenha comparações com o mesmo item e comparações repetidas
# exit()termina de executar o código, sem precisar ler o resto

