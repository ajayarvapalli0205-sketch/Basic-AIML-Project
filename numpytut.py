import numpy as np
arr=np.array([[1,2,3],[100,-200,6],[-1,2,-3],[9,8,7],[4,5,6]])
# approach 1

avg=np.array([])
n=len(arr)
for i in arr:
    s=0
    for j in i:
        s+=j
    # print(s)
    avg=np.append(avg,s/len(i))
print("using append method for an array 'avg' ",avg) 
print("Standard deviation",np.std(arr))
# approach 2

# avg2=np.zeros(len(arr))
# for i in range(len(arr)):
#     s=0
#     for j in arr[i]:
#         s+=j
#     avg2[i]=s/len(arr[i])
# print("'avg' array is created using np zeroes ",avg2)

# # approach 3 -> using numpy inbuilt
# avg3=np.mean(arr,axis=1)
# print("using numpy inbuilt" ,avg3)


# # replacing -ve's using indicies
# for i in range(len(arr)):
#     for j in range(len(arr[i])):
#         if arr[i][j]<0:
#             arr[i][j]=0
# print(arr)
# print("ARRAY 1")
# arr1=np.array([[1,2,3],[100,-200,6],[-1,2,-3],[9,8,7],[4,5,6]])
# arr1[arr1<0]=0
# print(arr1)

# # # numpy shortcuts 
# # # for mean->np.mean(arr,axis=1)
# # # for replacint -ve's arr[arr<0]=0

# # srt=np.array([9,8,6,5,4,4,6,7,9,4,3,57,5,4])
# # srt=np.sort(srt)
# # print(srt)
# # print(np.shape(srt))

# # five_up=(srt>=5)
# # print(srt[five_up])



# # (a >= 5)->only tuple returns boolean value
# # print((srt<5))

# # a[a < 5]-> returns actual numbers
# # print(srt[srt<5])

# # using tuple to print the actual values 
# # print(srt[(srt<5)])

print("Nothing updated")