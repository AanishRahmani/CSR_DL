a=int(input())
b=int(input())

adjMatrix=[[0]*(b+1) for _ in range(a+1)]

for i in range(b):
    u=int(input())
    v=int(input())
    adjMatrix[u][v]=1
    adjMatrix[v][u]=1
    
for row in adjMatrix:
    print(' '.join(map(str, row)))





