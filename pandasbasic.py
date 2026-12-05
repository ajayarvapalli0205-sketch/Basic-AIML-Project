import numpy as np
import pandas as pd
df=pd.read_csv(r"C:\Users\Ajay Kumar\OneDrive\Desktop\30day project\student_performance.csv")

# to find the feilds present in a data set use info() it results fileds and their data types
print(df.info())


# most chosen branch
print(df['Branch'].mode()) #it returns a series to get 1st most opted branch use mode()[0]

# print first 2 rows
print(df.head(2))

#  print 2 columns may be name and branch
print(df[['Name','Branch']])

#  no.of rows and columns
print(df.shape) #(rows.columns)

#  print no.of rows
print(df.shape[0]) #for cols shape[1]

# konwing the columns
print(df.columns) # it returns a series convert it into list using list(df.columns)
print(list(df.columns))

# for numerical data describe returns count(no.of non missing values),mean,std,min,25%,50%,75%,max
print(df.describe())

# for categorical data->it results count,unique(no.of distinct values),
# top(most frequently occuring value),freq(frequency of top)
print(df.describe(include='object'))

# using describe on a single column
print(df['Age'].describe())

# to access a specific feature like count or mean using describe for any column
print(df['Age'].describe()['count'])





