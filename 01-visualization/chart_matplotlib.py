from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

HERE = Path(__file__).parent

# 1. Load the data
df = pd.read_csv(HERE / "sales.csv")

# 2. Reshape it: one row per month, one column per category
pivot = df.pivot(index="month", columns="category", values="revenue")

# 3. Draw one line per category
fig, ax = plt.subplots(figsize=(10, 5))
for category in pivot.columns:
    ax.plot(pivot.index, pivot[category], marker="o", label=category)

# 4. Labels make the chart readable
ax.set_title("Monthly revenue by category, 2026")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.legend()
ax.grid(alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()

# 5. Save it as an image, then show it
plt.savefig(HERE / "revenue_by_category.png", dpi=150)
plt.show()