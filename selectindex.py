import pandas as pd

# df = pd.DataFrame({
#     'A':[1,2,3],
#     'B':[5,6,7],
#     'C':[7,8,9]
# })

# print(df['A'])
# print(df.loc[1])
# print(df.iloc[0:3])
# print(df[df['B']>4])

# #add new column
# df['D'] = df['A'] + df['B']
# print(df)

# #update a value 
# df.loc[1,'A'] = 100
# print(df)

# #drop column 
# df = df.drop(2,axis=0)
# print(df)

# #rename column
# df = df.rename(columns ={'A':'Alpha'})
# print(df)

# df = pd.DataFrame({
#     'name':['A','B','C','D'],
#     'Age':[34,24,35,40]
# })
# print(df)
# #filter age>30
# print(df[df['Age']>30])

#multiple conditions 
# print(df[ (df['Age']< 30) & (df['name'=='A']) ])

# print(df.sort_values(by='C',ascending=True))

# df = pd.DataFrame({
#     'Team':['A','B','A','B'],
#     'Points':[10,15,20,25]
# })
# df = df.groupby('Team').sum()
# print(df)

# df1 = pd.DataFrame({'A':[1,2,3]},index=['x','y','z'])
# df2 = pd.DataFrame({'B':[4,5,6]},index=['x','y','z'])

# print(df1.join(df2))

# df1 = pd.DataFrame({'A':[1,2,3]})
# df2 = pd.DataFrame({'B':[4,5,6]})

# print(pd.concat([df1,df2]))
# print(pd.concat([df1,df2]), axis = 1)


df = pd.DataFrame({
    'Date':['2023-01-01','2023-01-02','2023-01-03']
})
df['Date']=pd.to_datetime(df['Date'])
print(df['Date'].dt.month)
print(df['Date'].dt.day)

print(df[df['Date']>'2023-01-01'])