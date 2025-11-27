import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset('iris')
print(data)
palette = sns.color_palette()
sns.palplot(palette)
sns.lineplot(x = "sepal_length", y = "sepal_width", data=data)
plt.title("title using matplotlib")
plt.xlim(5)
plt.ylim(2)
plt.figure(figsize=(2,4))
sns.despine()
plt.show()