from pathlib import Path

import pandas as pd
import plotly.express as px

HERE = Path(__file__).parent

# 1. Load the data (no reshaping needed: Plotly works with the long table)
df = pd.read_csv(HERE / "sales.csv")

# 2. One line per category, with dots, labels and extra info on hover
fig = px.line(
    df,
    x="month",
    y="revenue",
    color="category",
    markers=True,
    hover_data=["orders"],
    title="Monthly revenue by category, 2026",
    labels={"month": "Month", "revenue": "Revenue", "category": "Category"},
)

# 3. Save as an interactive web page, then open it in the browser
fig.write_html(HERE / "revenue_by_category.html")
fig.show()