import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf

# Load data
df = pd.read_csv("/study/04-analysis/outputs/processed_staffing_agg.csv")

# 1. Paired t-test: Compare weekday vs weekend within facilities
# Pivot to get one row per facility-quarter with Weekday and Weekend ratios
pivot_df = df.pivot_table(index=['PROVNUM', 'CY_Qtr'], columns='IsWeekend', values='Ratio_Total').dropna()
pivot_df.columns = ['Weekday', 'Weekend']

t_stat, p_val = stats.ttest_rel(pivot_df['Weekday'], pivot_df['Weekend'])
print(f"Paired T-test: t={t_stat:.4f}, p={p_val:.4e}")

# 2. State-Level Premiums (Table 3)
state_results = []
for state in df['STATE'].unique():
    state_df = df[df['STATE'] == state]
    s_pivot = state_df.pivot_table(index=['PROVNUM', 'CY_Qtr'], columns='IsWeekend', values='Ratio_Total').dropna()
    s_pivot.columns = ['Weekday', 'Weekend']
    premium = (s_pivot['Weekend'].mean() - s_pivot['Weekday'].mean()) * 100
    t_s, p_s = stats.ttest_rel(s_pivot['Weekday'], s_pivot['Weekend'])
    state_results.append({
        'State': state,
        'Weekday Ratio (%)': s_pivot['Weekday'].mean() * 100,
        'Weekend Ratio (%)': s_pivot['Weekend'].mean() * 100,
        'Premium': premium,
        'p-value': p_s
    })

table3_df = pd.DataFrame(state_results).sort_values('Premium', ascending=False)
table3_df.columns = ['State', 'Weekday Ratio', 'Weekend Ratio', 'Premium', 'P-Value']
table3_df.to_latex("/study/04-analysis/outputs/tables/table3.tex", index=False, float_format="%.2f", column_format="lrrrr")

# 3. Temporal Trend Analysis (Figure 5)
# Aggregate by Quarter and DayType
qtr_trend = df.groupby(['CY_Qtr', 'IsWeekend'])[['Ratio_Total', 'Ratio_RN', 'Ratio_LPN', 'Ratio_CNA']].mean().unstack()
# Premium = Weekend - Weekday
premiums = (qtr_trend.xs(True, axis=1, level='IsWeekend') - qtr_trend.xs(False, axis=1, level='IsWeekend')) * 100

plt.figure(figsize=(12, 6))
for col in premiums.columns:
    plt.plot(premiums.index, premiums[col], marker='o', label=col.replace('Ratio_', ''))

plt.title("Temporal Trends in Weekend Contract Premium (2022-2024)")
plt.xlabel("Quarter")
plt.ylabel("Weekend Premium (%)")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("/study/04-analysis/outputs/figures/figure5.png", dpi=300)
plt.close()

# 4. Multivariable Regression (Table 4)
# Outcome: Weekend Premium at the facility-quarter level
pivot_df['Premium'] = (pivot_df['Weekend'] - pivot_df['Weekday']) * 100
# Merge back facility characteristics
fac_info = df[['PROVNUM', 'STATE', 'Region']].drop_duplicates()
reg_df = pivot_df.reset_index().merge(fac_info, on='PROVNUM')
# Map Quarter to numeric trend
qtr_map = {q: i for i, q in enumerate(sorted(df['CY_Qtr'].unique()))}
reg_df['QuarterTrend'] = reg_df['CY_Qtr'].map(qtr_map)

model = smf.ols('Premium ~ QuarterTrend + C(Region)', data=reg_df).fit()
with open("/study/04-analysis/outputs/tables/table4.tex", "w") as f:
    latex = model.summary().as_latex()
    latex = latex.replace('_', ' ') # Simple fix for LaTeX underscores
    f.write(latex)

print("Primary analysis complete.")
