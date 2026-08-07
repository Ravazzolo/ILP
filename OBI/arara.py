N,M=map(int, input().split())
gaiolas_necessarias=1+(N-1)*5
if gaiolas_necessarias<=M:
    print("S")
else:
    print("N")