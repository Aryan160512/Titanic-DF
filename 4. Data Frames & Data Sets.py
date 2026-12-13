import pandas as pd

#Loading CSV in Data Frame
dfTitanic = pd.read_csv('Titanic.csv')
print(dfTitanic)
print('-' * 150)

print(dfTitanic.head(10))
print('-' * 150)

print(dfTitanic[['Name', 'Age']])
print('-' * 150)

print(dfTitanic['Age'].max())
print('-' * 150)

#Checking the Data Type of Each Column
print(dfTitanic.dtypes)
print('-' * 150)

#Filtering out limited columns
passengerInfo = dfTitanic[['Name', 'Age', 'Pclass', 'Survived']]
print(passengerInfo.head(4))
print('-' * 150)

#People who are above 60
above60 = dfTitanic['Age'] >= 60
namesAbove60 = dfTitanic[above60]
print(namesAbove60)
print('-' * 150)

#Females in 1st Class
femalesDf = dfTitanic[dfTitanic['Sex'] == 'female']
femalesInFirstClassDf = femalesDf[femalesDf['Pclass'] == 1]
print(femalesInFirstClassDf) 
print('-' * 150)

#Average Fare for 3rd Class Passengers
thirdClass = dfTitanic[dfTitanic['Pclass'] == 3]
print(f'Average Fare: {thirdClass['Fare'].mean()}')
print('-' * 150)

#Survivor Children
children = dfTitanic[dfTitanic['Age'] < 12]
childrenSurvived = children[children['Survived'] == 1]
print(childrenSurvived)
print('-' * 150)