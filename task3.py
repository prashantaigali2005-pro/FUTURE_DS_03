import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv(r"C:\Sales_Project\marketing funnel\marketing_funnel.csv")

print(df.head())

# -------------------------------
# CALCULATIONS (SAFE + CLEAN)
# -------------------------------
df["Lead_Conversion_Rate"] = (df["Leads"] / df["Visitors"]) * 100
df["Customer_Conversion_Rate"] = (df["Customers"] / df["Leads"]) * 100
df["Overall_Conversion"] = (df["Customers"] / df["Visitors"]) * 100

df["Cost_Per_Lead"] = df["Ad_Spend"] / df["Leads"]
df["Cost_Per_Customer"] = df["Ad_Spend"] / df["Customers"]

# -------------------------------
# CHANNEL SUMMARY
# -------------------------------
channel_summary = df.groupby("Channel").sum(numeric_only=True)

channel_summary["CPA"] = channel_summary["Ad_Spend"] / channel_summary["Customers"]

print("\nChannel Summary:\n", channel_summary)

# -------------------------------
# FUNNEL TOTALS
# -------------------------------
total_visitors = df["Visitors"].sum()
total_leads = df["Leads"].sum()
total_customers = df["Customers"].sum()

drop_leads = total_visitors - total_leads
drop_customers = total_leads - total_customers

print("\nFUNNEL SUMMARY")
print("Visitors:", total_visitors)
print("Leads:", total_leads)
print("Customers:", total_customers)

print("\nDrop Visitors to Leads:", drop_leads)
print("Drop Leads to Customers:", drop_customers)

# -------------------------------
# ALL GRAPHS IN ONE (IMPORTANT)
# -------------------------------
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# 1. Visitors
sns.barplot(x=channel_summary.index, y=channel_summary["Visitors"], ax=axes[0])
axes[0].set_title("Visitors by Channel")
axes[0].tick_params(axis='x', rotation=45)

# 2. Customers
sns.barplot(x=channel_summary.index, y=channel_summary["Customers"], ax=axes[1])
axes[1].set_title("Customers by Channel")
axes[1].tick_params(axis='x', rotation=45)

# 3. Cost Per Customer
sns.barplot(x=channel_summary.index, y=channel_summary["CPA"], ax=axes[2])
axes[2].set_title("Cost Per Customer")
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

# -------------------------------
# FUNNEL GRAPH (BONUS)
# -------------------------------
stages = ["Visitors", "Leads", "Customers"]
values = [total_visitors, total_leads, total_customers]

plt.figure()
plt.bar(stages, values)
plt.title("Marketing Funnel")
plt.show()