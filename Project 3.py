import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# A dummy dataset
data = {
    'Date': pd.to_datetime(['2025-01-01', '2025-01-02', '2025-01-03', '2025-01-04', '2025-01-05']),
    'Description': ['Starbucks', 'Landlord Inc', 'Shell Gas', 'Whole Foods', 'Netflix'],
    'Amount': [5.50, 1200.00, 45.00, 85.20, 15.99]
}

df = pd.DataFrame(data)
print(df)

# Define conditions
conditions = [
    df['Description'].str.contains('Starbucks|Whole Foods'),
    df['Description'].str.contains('Landlord'),
    df['Description'].str.contains('Shell'),
    df['Description'].str.contains('Netflix')
]

# Define corresponding categories
categories = ['Food', 'Rent', 'Transport', 'Subscriptions']

# Use NumPy to assign categories
df['Category'] = np.select(conditions, categories, default='Other')


# Group by category and sum the amounts
category_totals = df.groupby('Category')['Amount'].sum()

print(category_totals)


# Create a figure
plt.figure(figsize=(8, 6))

# Plot a pie chart
plt.pie(category_totals, labels=category_totals.index, autopct='%1.1f%%', startangle=140, colors=['Blue', 'Red', 'Yellow', 'Pink'], shadow = 'True')

plt.title('Spending Distribution by Category')
plt.show()
