print("Enter marks of 5 subjects")
marks=list(map(int,input().split()))
total=sum(marks)
print("Total marks",total)
percentage=(total/(5*40))/100
