l = [3,5,1,2,0,0,1,3,4,0]
r = []
s =0
for i in range(0,len(l)-3):
    for j in range(i,i+3):
        s = s+l[j]
    r.append(s)
    s=0
print(r)
