import matplotlib.pyplot as plt 
import seaborn as sns

df = sns.load_dataset('tips')
df.head()
print(df.head())


df = sns.load_dataset('tips')
sns.jointplot(x='total_bill', y='tip', data=df, kind='scatter', color='blue')
plt.show()

df = sns.load_dataset('tips')
sns.jointplot(x='total_bill', y='tip', data=df, kind='hex', color='green')
plt.show()

df = sns.load_dataset('tips')
sns.pairplot(df, hue='sex', palette='Set1')
plt.show()

df = sns.load_dataset('tips')
sns.rugplot(df['total_bill'], color='black')
plt.show()
 