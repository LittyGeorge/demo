s="malayalam"
c=''
d={}
count=0
for i in s:
    if i not in c:
        c=c+i
        count=1
        d[i]=count
    else:
        count+=1
        d[i]=count
print(d)