import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
weather = pd.read_csv('weather.csv')
print (weather.head())

sns.set_style ('whitegrid')
#sns.displot (weather['temperature'])
#sns.barplot (weather['wind_speed'])
#sns.displot (weather['humidity'])
#sns.pairplot (weather)
#sns.jointplot (x='temperature', y='humidity', data=weather, kind = 'kde')
#sns.pairplot (weather, vars=['temperature', 'humidity', 'air_pollution_index'])
#sns.stripplot (weather ['temperature'])
#sns.swarmplot (weather ['temperature'])
#sns.boxplot (weather ['humidity'])
#sns.countplot (weather ['air_pollution_index'])
#sns.pointplot (weather ['temperature'])
#sns.lmplot (x='temperature', y='humidity', data=weather)
plt.show()


