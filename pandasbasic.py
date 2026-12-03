import numpy as np
import pandas as pd
df=pd.read_csv(r"C:\Users\Ajay Kumar\OneDrive\Desktop\30day project\student_performance.csv")

# to find the feilds present in a data set use info() it results fileds and their types
print(df.info())


# most chosen branch
print(df['Branch'].mode()) #it returns a series to get 1st most opted branch use mode()[0]

#print first 2 rows
print(df.head(2))

# print 2 columns may be name and branch
print(df[['Name','Branch']])

