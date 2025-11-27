import matplotlib.pyplot as plt

x = [3 , 1 , 3 ]
y = [3 , 2 , 1 ]
plt.plot(x, y)
plt.title("Line chart")
plt.legend(["line"])
plt.show()

x = [3 , 1 , 3 ]
y = [3 , 2 , 1 ]
plt.bar(x, y)
plt.title("Bar chart")
plt.legend(["bar"])
plt.show()

x = [3 , 1 , 3 ]
y = [3 , 2 , 1 ]
plt.scatter(x, y)
plt.title("Scatter plot")
plt.legend(["scatter"])
plt.show()

x = [3 , 1 , 3 ]
y = [3 , 2 , 1 ]
plt.hist(y)
plt.title("Histogram")
plt.legend(["histogram"])
plt.show()