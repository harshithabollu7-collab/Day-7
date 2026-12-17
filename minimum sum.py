l = list(map(int,input().split()))
k = 4
i = 0
j = 0
s =0
for i in range(k):
    s+=l[i]
max=s
for i in range(k,len(l)):
    s+=l[i]-l[i-k]
    if max>s:
        max=s
print(max)

