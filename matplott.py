from matplotlib import pyplot as plt
import numpy as np
import pandas as pd
#linechart
'''month=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
population_Growth=['1.427B','1.428B','1.429B','1.430B','1.431B','1.432','1.433B','1.434B','1.435B','1.439B','1.440B','1.446B']
plt.plot(month,population_Growth,color='g',marker='*',markersize=9)
plt.title('Population_Growth_in_india_2024')
plt.xlabel('month')
plt.ylabel('population_Growth')
plt.show()'''

'''#scatter chart
days=['sun','mon','tues','wed','thurs','fri','sat']
rainfall=['3cm','4cm','5cm','6cm','7cm','8cm','9cm']
plt.scatter(days, rainfall, c="blue", s=100, marker="*", edgecolors="black", alpha=0.8)
plt.title("Rainfall over Days", fontsize=16, fontweight="bold")
plt.xlabel("Days", fontsize=12)
plt.ylabel("Rainfall (mm)", fontsize=12)
plt.grid(True, linestyle="--", alpha=1,color='#556B2F')
plt.show()'''
'''
#using dataset
df=pd.read_csv('nba.csv')
df.plot.scatter(x='Age', y='Weight', c="blue", s=100, marker="*", edgecolors="black", alpha=0.8)
plt.title("Weight_calculation", fontsize=16, fontweight="bold")
plt.xlabel("Age", fontsize=12)
plt.ylabel("Weight", fontsize=12)
plt.grid(True, linestyle="--", alpha=1,color='#556B2F')
plt.show()
'''
#Bar chart
days=['sun','mon','tues','wed','thurs','fri','sat']
rainfall=['4cm','3cm','5cm','2cm','6cm','1cm','9cm']
plt.bar(days,rainfall,color={"blue","red","blue","red","blue","red","blue"})
plt.xlabel("Days",fontsize=16)
plt.ylabel("Rainfall",fontsize=16)
plt.grid(True,linestyle='-', alpha=0.5)
plt.show()
