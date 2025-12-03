import pandas as pd
import numpy as np
import polars as pl

df = pd.read_csv('dataset_examen.csv')
#Edad
print('valores nulos antes de la limpieza\n')
print(df.isnull().sum())
print('\n')

df.loc[(df['Age'] < 18) | (df['Age']>70)] = np.nan

media = df['Age'].mean()
mediana = df['Age'].median()
moda = df['Age'].mode()[0]

#Edad
print(f'Media de Edad: {media}')
print(f'Mediana de Edad: {mediana}')
print(f'Moda de Edad: {moda}\n')

#Lipieza de la columna salario
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')

#Salary
mediaS = df['Salary'].mean()
medianaS = df['Salary'].median()
modaS = df['Salary'].mode()[0]

#Satisfaction
mediaSa = df['Satisfaction'].mean()
medianaSa = df['Satisfaction'].median()
modaSa = df['Satisfaction'].mode()[0]

#Limpieza de la columna años de experiencia
df.loc[df['YearsExperience'] < 0, 'YearsExperience'] = np.nan
mediaY = df['YearsExperience'].mean()
medianaY = df['YearsExperience'].median()
modaY = df['YearsExperience'].mode()[0]


#Salario
print(f'Media de Salario: {mediaS}')
print(f'Mediana de Salario: {medianaS}')
print(f'Moda de Salario: {modaS}\n')


#Satisfaccion
print(f'Media de Satisfaccion: {mediaSa}')
print(f'Mediana de Satisfaccion: {medianaSa}')
print(f'Moda de Satisfaccion: {modaSa}\n')

#Años de experiencia
print(f'Media de años de experiencia: {mediaY}')
print(f'Mediana de años de experiencia: {medianaY}')
print(f'Moda de años de experiencia: {modaY}\n')

print('valores no utiliazbles para el analisis de los datos\n')
print(df.isnull().sum())
print('\n')

df.fillna(method='ffill', inplace=True)

print(df.isnull().sum())
media1 = df['Age'].mean()
mediana1 = df['Age'].median()
moda1 = df['Age'].mode()[0]

#Edad
print(f'Media de Edad: {media1}')
print(f'Mediana de Edad: {mediana1}')
print(f'Moda de Edad: {moda1}\n')

#Salary
mediaS1 = df['Salary'].mean()
medianaS1 = df['Salary'].median()
modaS1 = df['Salary'].mode()[0]

#Satisfaction
mediaSa1 = df['Satisfaction'].mean()
medianaSa1 = df['Satisfaction'].median()
modaSa1 = df['Satisfaction'].mode()[0]

#Años
mediaY1 = df['YearsExperience'].mean()
medianaY1 = df['YearsExperience'].median()
modaY1 = df['YearsExperience'].mode()[0]


#Salario
print(f'Media de Salario: {mediaS1}')
print(f'Mediana de Salario: {medianaS1}')
print(f'Moda de Salario: {modaS1}\n')


#Satisfaccion
print(f'Media de Satisfaccion: {mediaSa1}')
print(f'Mediana de Satisfaccion: {medianaSa1}')
print(f'Moda de Satisfaccion: {modaSa1}\n')

#Años de experiencia
print(f'Media de años de experiencia: {mediaY1}')
print(f'Mediana de años de experiencia: {medianaY1}')
print(f'Moda de años de experiencia: {modaY1}\n')

print(df.isnull().sum())


df_Polar = pl.read_csv('dataset_examen.csv')
print(df_Polar)
