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
print(f'Media de Edad: {media:.2f}')
print(f'Mediana de Edad: {mediana:.2f}')
print(f'Moda de Edad: {moda:.2f}\n')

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
print(f'Media de Salario: {mediaS:.2f}')
print(f'Mediana de Salario: {medianaS:.2f}')
print(f'Moda de Salario: {modaS:.2f}\n')


#Satisfaccion
print(f'Media de Satisfaccion: {mediaSa:.2f}')
print(f'Mediana de Satisfaccion: {medianaSa:.2f}')
print(f'Moda de Satisfaccion: {modaSa:.2f}\n')

#Años de experiencia
print(f'Media de años de experiencia: {mediaY:.2f}')
print(f'Mediana de años de experiencia: {medianaY:.2f}')
print(f'Moda de años de experiencia: {modaY:.2f}\n')

print('valores no utiliazbles para el analisis de los datos\n')
print(df.isnull().sum())
print('\n')
# metodo antiguo
# df.fillna(method='bfill', inplace=True)
# metono mas recomendado
df.bfill(inplace=True)


print(df.isnull().sum())
media1 = df['Age'].mean()
mediana1 = df['Age'].median()
moda1 = df['Age'].mode()[0]

#Edad
print(f'Media de Edad: {media1:.2f}')
print(f'Mediana de Edad: {mediana1:.2f}')
print(f'Moda de Edad: {moda1:.2f}\n')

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
print(f'Media de Salario: {mediaS1:.2f}')
print(f'Mediana de Salario: {medianaS1:.2f}')
print(f'Moda de Salario: {modaS1:.2f}\n')


#Satisfaccion
print(f'Media de Satisfaccion: {mediaSa1:.2f}')
print(f'Mediana de Satisfaccion: {medianaSa1:.2f}')
print(f'Moda de Satisfaccion: {modaSa1:.2f}\n')

#Años de experiencia
print(f'Media de años de experiencia: {mediaY1:.2f}')
print(f'Mediana de años de experiencia: {medianaY1:.2f}')
print(f'Moda de años de experiencia: {modaY1:.2f}\n')

print(df.isnull().sum())

# Polars y redondeo

df_Polar = pl.read_csv('dataset_examen.csv')
if 'Age' in df_Polar.columns and 'YearsExperience' in df_Polar.columns and 'Salary' in df_Polar.columns:
	df_Polar = df_Polar.with_columns(
		pl.col('Age').cast(pl.Float64).round(2).alias('Age'),
		pl.col('YearsExperience').cast(pl.Float64).round(2).alias('YearsExperience'),
		# Funcion para remplacar los valores con la condicion pasandolo a nulo
		pl.col('Salary').str.replace_all(r'[^0-9\.-]', '').cast(pl.Float64).round(2).alias('Salary')
	)
print(df_Polar)
