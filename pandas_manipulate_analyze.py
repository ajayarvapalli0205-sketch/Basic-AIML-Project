import pandas as pd

# manipulation means adding,deleting,modifying,sorting,renaming data
data = {
    "Name": ["Ajay", "Ravi", "Kiran", "Arun", "Sita"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [85, 90, 78, 95, 88],
    "City": ["Hyderabad", "Khammam", "Warangal",
             "Hyderabad", "Khammam"]
}

df = pd.DataFrame(data)

# adding a new column
df['Gender']=['m','m','m','m','f']
print(df.columns)

# ? adding rows
df.loc[df.shape[0]]=['Abhi',19,100,'Warangal','m']
print(df.tail(1))

#  to add more rows create a new dataframe of that rows and add it to existing one
new_data=pd.DataFrame({
    'Name':['zubbi','Chaitu'],
    'Age':[21,20],
    'Marks':[99,100],
    'Gender':['m','m']
})
df=pd.concat([df,new_data],ignore_index=True)

print(df)
# delete -> df.drop('col_name',axis=1,inplace=True), for multiple cols use [clo1,col2]
# delete rows df.drop(idx,axis=0,inplace=True)

df.drop('Gender',axis=1,inplace=True)
print(df.columns)
# print(len(df))
df.drop(2,axis=0,inplace=True)
# print(len(df))

# updating col
df.loc[df['Marks']<90,'Marks']=92
print(df['Marks'])

# update cell
df.loc[0,"Marks"]=1000 #0th row and Marks col
# print(df.loc[0])

# sorting
df.sort_values(by='Marks',ascending=True,inplace=True) #whole records are arranged in ascendign order based on marks
#for descending order ascendinf=False
print(df)

# sort based on multiple values
# sort_values(by=['col1',col2],ascendinf=[True,False])

# renaming cols
df.rename(columns={'Name':'NAME'},inplace=True)
print(df.columns)


# analysis
print(df['Marks'].mean())
print(df['Marks'].median())
print(df['City'].mode())
print(df['City'].value_counts()) # frequency of each city

# groupby() is used to group rows based on a particular column and perform 
# calculations on each group.
print(df.groupby('City')['Marks'].mean()) #grouped all cities and marks 
# belongs to that cities and found means of eah city

print(df['Marks'].agg(['mean','median','max','min']))

# converting data frame into csv file 
df.to_csv("studata.csv",index=False)