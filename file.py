import numpy as np
import matplotlib.pyplot as plt

car = np.array(['Toyota', 'Honda', 'Ford', 'BMW', 'Audi', 'Mercedes','Tesla'])
weight = np.array([1500, 1200, 1600, 1400, 1300, 1700, 2200])

colors = np.array(['red', 'blue', 'green', 'purple', 'orange', 'cyan', 'magenta'])
sizes = np.array([50, 80, 100, 120, 150, 180, 200]) 
plt.bar(car, weight, color=colors, width=0.4)
plt.xlabel('Cars')
plt.ylabel('Weight (kg)')
plt.title('Car Weight Distribution')
plt.show()