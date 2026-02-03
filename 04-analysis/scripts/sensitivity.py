import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("/study/04-analysis/outputs/processed_staffing_agg.csv")

# 1. Exclude small facilities (using census as proxy, <50 residents mean)
fac_census = df.groupby('PROVNUM')['MDScensus'].mean()
large_facs = fac_census[fac_census >= 50].index
df_large = df[df['PROVNUM'].isin(large_facs)]

# 2. Exclude COVID surge periods
# Surge Q2 2022, Q1 2023
non_surge_qtrs = [q for q in df['CY_Qtr'].unique() if q not in ['2022Q2', '2023Q1']]
df_no_surge = df[df['CY_Qtr'].isin(non_surge_qtrs)]

# Calculate premiums for sensitivity
def get_premium(data):
    p = data.pivot_table(index=['PROVNUM', 'CY_Qtr'], columns='IsWeekend', values='Ratio_Total').dropna()
    p.columns = ['Weekday', 'Weekend']
    return (p['Weekend'].mean() - p['Weekday'].mean()) * 100

results = {
    'Full Sample': get_premium(df),
    'Large Facilities Only (>=50)': get_premium(df_large),
    'Excluding COVID Surges': get_premium(df_no_surge)
}

with open("/study/04-analysis/outputs/sensitivity_results.txt", "w") as f:
    f.write(str(results))

print("Sensitivity analysis complete.")
