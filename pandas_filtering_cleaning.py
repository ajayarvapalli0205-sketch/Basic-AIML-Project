import pandas as pd
df=pd.read_csv(r"C:\Users\Ajay Kumar\OneDrive\Desktop\30day project\student_performance.csv")

# columns
# print(df.columns)

# single column access
# print(df['Name'])
# multiple columns access
# print(df[['Name','Branch']])

# loc and iloc are used to select rows
# loc[row,col]

# print(df.loc[2]) #accessing 2nd row, 
#to select multiple rows use loc[start:end](start and end both are included)

# print(df.loc[2,'Name']) #using row and column

# accessing specific rows and columns
# print(df.loc[0:2,['Name','Branch']])

# loc uses column labels but iloc uses column index
# print(df.iloc[0,2]) #accessing 0th row 2nd column

# access multiple rows and cols
print(df.iloc[0:2,0:3]) #ending indicies are excluded 


