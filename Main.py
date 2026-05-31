import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns
df=pd.read_csv("FuelConsumption.csv")
print(df.head())
print(df.isnull())
print(df.columns)
sns.countplot(x=df["CO2EMISSIONS"])
plt.show()
sns.set_style('whitegrid')
sns.set_context('paper')
sns.countplot(x=df['CO2EMISSIONS'],palette='viridis')
plt.show()
sns.set_context('notebook')
sns.countplot(x=df['CO2EMISSIONS'],palette='viridis')
plt.show()
sns.set_context('talk')
sns.countplot(x=df['CO2EMISSIONS'],palette='viridis')
plt.show()
sns.set_context('poster')
sns.countplot(x=df['CO2EMISSIONS'],palette='viridis')
plt.show()
