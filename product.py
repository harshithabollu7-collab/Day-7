l = list(map(int,input().split()))
k = 4
i = 0
j = 0
s =1
r = []
for i in range(k):
    s=s*l[i]
r.append(s)
for i in range(k,len(l)):
    s=s*l[i]//l[i-k]
    r.append(s)
print(r)


