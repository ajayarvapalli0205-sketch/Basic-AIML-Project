# objects in pandas -> Series and DataFrame
import numpy as np
import pandas as pd
data={'names':['ajay','kumar'],'branch':['cse','ecs']}
df=pd.DataFrame(data)
# print(df)

# for naming the indicies
df=pd.DataFrame(data,index=['students','branches'])
# print(df)

# creating Series
l=[7,9,6,5,4,3,1]
s=pd.Series(l)
# print(s)

file_load=pd.read_csv(r"C:\Users\Ajay Kumar\OneDrive\Desktop\30day project\student_performance.csv")
print(file_load.shape)
print(file_load.head)
