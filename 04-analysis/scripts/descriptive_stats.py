import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_theme(style="whitegrid")

# Load data
agg_df = pd.read_csv("/study/04-analysis/outputs/processed_staffing_agg.csv")
heatmap_data = pd.read_csv("/study/04-analysis/outputs/heatmap_data.csv")

# Table 2: Contract Dependency by Day of Week (Simplified to Weekday/Weekend here)
# For true 7-day, I would need the full_df, but I can use heatmap_data for the mean
table2 = heatmap_data.pivot(index='DayOfWeek', columns='STATE', values='Ratio_Total').mean(axis=1).reset_index()
table2.columns = ['DayOfWeek', 'Contract Ratio']
# Map DayOfWeek names
days = {0: 'Monday', 1: 'Tuesday', 2: 'Wednesday', 3: 'Thursday', 4: 'Friday', 5: 'Saturday', 6: 'Sunday'}
table2['Day'] = table2['DayOfWeek'].map(days)
table2['Contract Ratio'] = table2['Contract Ratio'] * 100
table2[['Day', 'Contract Ratio']].to_latex("/study/04-analysis/outputs/tables/table2.tex", index=False, float_format="%.2f", column_format="lc")

# Figure 2: 7-Day Contract Dependency Heatmap
plt.figure(figsize=(12, 10))
pivot_heatmap = heatmap_data.pivot(index="STATE", columns="DayOfWeek", values="Ratio_Total")
# Sort states by overall mean
state_order = heatmap_data.groupby('STATE')['Ratio_Total'].mean().sort_values(ascending=False).index
pivot_heatmap = pivot_heatmap.reindex(state_order)
pivot_heatmap.columns = [days[i] for i in pivot_heatmap.columns]

sns.heatmap(pivot_heatmap * 100, cmap="YlOrRd", annot=False, cbar_kws={'label': 'Mean Contract Ratio (%)'})
plt.title("7-Day Contract Dependency Heatmap by State")
plt.xlabel("Day of Week")
plt.ylabel("State")
plt.tight_layout()
plt.savefig("/study/04-analysis/outputs/figures/figure2.png", dpi=300)
plt.close()

# Figure 3: Weekend vs. Weekday Scatter by State
state_agg = agg_df.groupby(['STATE', 'Region', 'IsWeekend'])['Ratio_Total'].mean().unstack()
state_agg.columns = ['Weekday', 'Weekend']
plt.figure(figsize=(10, 8))
sns.scatterplot(data=state_agg.reset_index(), x='Weekday', y='Weekend', hue='Region', s=100)
plt.plot([0, state_agg.max().max()], [0, state_agg.max().max()], 'k--', alpha=0.5) # 45 degree line
plt.title("Weekend vs. Weekday Contract Ratio by State")
plt.xlabel("Weekday Contract Ratio (%)")
plt.ylabel("Weekend Contract Ratio (%)")
plt.tight_layout()
plt.savefig("/study/04-analysis/outputs/figures/figure3.png", dpi=300)
plt.close()

# Figure 6: Top 15 States by Weekend Contract Premium
state_agg['Premium'] = (state_agg['Weekend'] - state_agg['Weekday']) * 100
top_15 = state_agg['Premium'].sort_values(ascending=False).head(15)

plt.figure(figsize=(10, 6))
top_15.plot(kind='barh', color='darkred')
plt.title("Top 15 States by Weekend Contract Premium")
plt.xlabel("Weekend Premium (Weekend % - Weekday %)")
plt.ylabel("State")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("/study/04-analysis/outputs/figures/figure6.png", dpi=300)
plt.close()

print("Descriptive statistics and figures generated.")
