import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("books.csv")

# Convert Price to numeric
df["Price"] = df["Price"].replace("£", "", regex=True)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Top 10 books by price
top_books = df.sort_values("Price", ascending=False).head(10)

# Create bar chart
plt.figure(figsize=(10,5))
plt.bar(top_books["Book Name"], top_books["Price"])
plt.xticks(rotation=90)
plt.xlabel("Book Name")
plt.ylabel("Price")
plt.title("Top 10 Most Expensive Books")

plt.tight_layout()
plt.savefig("books_chart.png")
plt.show()

print("Chart saved successfully as books_chart.png")