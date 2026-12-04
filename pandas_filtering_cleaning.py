import pandas as pd
df=pd.read_csv(r"C:\Users\Ajay Kumar\OneDrive\Desktop\30day project\student_performance.csv")

# columns
print(df.columns)

# single column access
print(df['Name'])
# multiple columns access
print(df[['Name','Branch']])

# loc and iloc are used to select rows
# loc[row,col]

print(df.loc[2]) #accessing 2nd row, 
#to select multiple rows use loc[start:end](start and end both are included)

print(df.loc[2,'Name']) #using row and column

# accessing specific rows and columns
print(df.loc[0:2,['Name','Branch']])

# loc uses column labels but iloc uses column index
print(df.iloc[0,2]) #accessing 0th row 2nd column

# access multiple rows and cols
print(df.iloc[0:2,0:3]) #ending indicies are excluded 

# filetering
print(df['Marks']>90) # it prints the boolean value of each record 
# to print records that are satisfying the give condition 
print(df[df['Marks']>90])

# for applying multiple conditions use & , | ,~ 
# i want records of student whose marks >90 and city belongs to khammam
print(df[(df['Marks']>90) & (df['City']=='Khammam')]) #() are mandatory while using & , | ,~

print(df[~(df['City']=='Khammam') & (df['Marks']>90)]) 

# cleaning
# check the records which are null
print(df.isnull()) #returns True if any value is empty

# count no.of null values of each column
print(df.isnull().sum())

# remove rows that are containg null values by default
print(df.dropna(inplace=True)) #dropna() removes records and to update 
# the dataframe we need to reassing updated df  i.e df=df.dropna() instead df.dropna(inplace=True)

# fill missing values
df['Age']=df['Age'].fillna(df['Age'].mean()) #filling  missing values of age col with it's col avg

# removing duplicates
# find duplicates first
print(df.duplicated()) #The first occurrence is False; the repeated occurrence is True.
print(df.drop_duplicates(inplace=True))

# romove duplicates based on a particular col
print(df.drop_duplicates(subset=['Name'],inplace=True))

# convert dtypes
# df['Age']=df['Age'].astype(int)-> converting datatype of age from some other to int

# replaincg
df['City']=df['City'].replace('Hyderabad','Hyd') #replacing hy with hyderabad

print(df['City'])

# replacing multiple values
df['City']=df['City'].replace({'Hyd':'Hyderabad','Khammam':'Kmm'})
print(df['City'])

