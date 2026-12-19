# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 5
# Question Number: 5.3

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

np.random.seed(42)

months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

revenue = np.array([45,48,52,50,58,62,65,70,68,75,82,90])
expenses = np.array([30,32,35,33,38,40,42,45,44,48,50,55])
profit = revenue - expenses
ads = np.array([5,6,7,6,8,9,10,11,10,12,13,15])

categories = ["Electronics","Clothing","Food","Others"]
sales = [250,180,150,120]
orders = np.random.randint(100,5000,200)

plt.style.use("ggplot")
fig, axes = plt.subplots(2,2,figsize=(13,9))

ax = axes[0,0]
ax.plot(months,revenue,"o-",label="Revenue")
ax.plot(months,expenses,"s-",label="Expenses")
ax.set(title="Monthly Revenue vs Expenses",ylabel="Amount (Thousands)")
ax.tick_params(axis="x",rotation=45)
ax.legend()

ax = axes[0,1]
ax.scatter(ads,profit,color="green",label="Monthly Profit")
ax.set(title="Advertising vs Profit",xlabel="Ad Spend (Thousands)",
       ylabel="Profit (Thousands)")
ax.legend()

ax = axes[1,0]
ax.bar(categories,sales,color=["royalblue","orange","green","purple"],
       label="Category Sales")
ax.set(title="Product Category Sales",ylabel="Sales (Thousands)")
ax.legend()

ax = axes[1,1]
ax.hist(orders,bins=10,color="steelblue",edgecolor="black",label="Orders")
ax.set(title="Order Value Distribution",xlabel="Order Value",ylabel="Frequency")
ax.legend()

fig.suptitle("Executive Business Analytics Dashboard\nShailesh Kumar Gupta | RU-25-11326",
             fontsize=17,fontweight="bold")

plt.tight_layout(rect=[0,0,1,0.93])
plt.savefig(Path(__file__).parent / "dashboard.png",dpi=200)
plt.close()

print("Dashboard generated successfully.")
