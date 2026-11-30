f=open("studentdata.txt","r")
l=f.readlines()
f.close()
total=[]
for i in l[1:]:
    record=i.split(",")
    total.append(record)
# print(total)
sub1=0
sub2=0
sub3=0
for i in total:
    for j in range(len(i)):
        if j==2:
            sub1+=int(i[j])
        if j==3:
            sub2+=int(i[j])
        if j==4:
            sub3+=int(i[j])
print("Python Average:",sub1/len(total))
print("Java Average:",sub2/len(total))
print("DBMS Average:",sub3/len(total))

