import pandas as pd
import numpy as np
import os
from datetime import datetime

# Define Regions
REGIONS = {
    'Northeast': ['CT', 'ME', 'MA', 'NH', 'RI', 'VT', 'NJ', 'NY', 'PA'],
    'Midwest': ['IL', 'IN', 'MI', 'OH', 'WI', 'IA', 'KS', 'MN', 'MO', 'NE', 'ND', 'SD'],
    'South': ['DE', 'FL', 'GA', 'MD', 'NC', 'SC', 'VA', 'DC', 'WV', 'AL', 'KY', 'MS', 'TN', 'AR', 'LA', 'OK', 'TX'],
    'West': ['AZ', 'CO', 'ID', 'MT', 'NV', 'NM', 'UT', 'WY', 'AK', 'CA', 'HI', 'OR', 'WA']
}
STATE_TO_REGION = {state: region for region, states in REGIONS.items() for state in states}

HOLIDAYS = [
    '20211231', '20220117', '20220221', '20220530', '20220620', '20220704', '20220905', '20221010', '20221111', '20221124', '20221226',
    '20230102', '20230116', '20230220', '20230529', '20230619', '20230704', '20230904', '20231009', '20231110', '20231123', '20231225',
    '20240101', '20240115', '20240219', '20240527', '20240619', '20240704', '20240902', '20241014', '20241111', '20241128', '20241225'
]

QUARTERS = ['2022Q1', '2022Q2', '2022Q3', '2022Q4', '2023Q1', '2023Q2', '2023Q3', '2023Q4', '2024Q1', '2024Q2']

def process_quarter(qtr):
    file_path = f"/data/PBJ_dailynursestaffing_CY{qtr}.csv"
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return None, None
    
    cols = ['PROVNUM', 'STATE', 'COUNTY_FIPS', 'WorkDate', 'MDScensus',
            'Hrs_RN', 'Hrs_RN_emp', 'Hrs_RN_ctr',
            'Hrs_LPN', 'Hrs_LPN_emp', 'Hrs_LPN_ctr',
            'Hrs_CNA', 'Hrs_CNA_emp', 'Hrs_CNA_ctr']
    
    # Process in chunks to save memory
    agg_chunks = []
    heatmap_chunks = []
    
    # Note: Using low_memory=False to avoid DtypeWarning
    for chunk in pd.read_csv(file_path, usecols=cols, encoding='latin1', chunksize=100000, low_memory=False):
        chunk = chunk[chunk['MDScensus'] > 0]
        chunk['WorkDateStr'] = chunk['WorkDate'].astype(str)
        chunk = chunk[~chunk['WorkDateStr'].isin(HOLIDAYS)]
        
        chunk['Hrs_Total'] = chunk['Hrs_RN'] + chunk['Hrs_LPN'] + chunk['Hrs_CNA']
        chunk = chunk[chunk['Hrs_Total'] > 0]
        
        chunk['HPRD_Total'] = chunk['Hrs_Total'] / chunk['MDScensus']
        chunk = chunk[chunk['HPRD_Total'] <= 12]
        
        chunk['Ratio_RN'] = chunk['Hrs_RN_ctr'] / chunk['Hrs_RN']
        chunk['Ratio_LPN'] = chunk['Hrs_LPN_ctr'] / chunk['Hrs_LPN']
        chunk['Ratio_CNA'] = chunk['Hrs_CNA_ctr'] / chunk['Hrs_CNA']
        chunk['Ratio_Total'] = (chunk['Hrs_RN_ctr'] + chunk['Hrs_LPN_ctr'] + chunk['Hrs_CNA_ctr']) / chunk['Hrs_Total']
        
        chunk[['Ratio_RN', 'Ratio_LPN', 'Ratio_CNA']] = chunk[['Ratio_RN', 'Ratio_LPN', 'Ratio_CNA']].fillna(0)
        chunk['Date'] = pd.to_datetime(chunk['WorkDateStr'], format='%Y%m%d')
        chunk['DayOfWeek'] = chunk['Date'].dt.dayofweek
        chunk['IsWeekend'] = chunk['DayOfWeek'].isin([5, 6])
        chunk['CY_Qtr'] = qtr
        
        # Aggregate chunk
        agg_c = chunk.groupby(['PROVNUM', 'STATE', 'CY_Qtr', 'IsWeekend']).agg({
            'Ratio_Total': 'mean',
            'Ratio_RN': 'mean',
            'Ratio_LPN': 'mean',
            'Ratio_CNA': 'mean',
            'HPRD_Total': 'mean',
            'MDScensus': 'mean'
        }).reset_index()
        agg_chunks.append(agg_c)
        
        heat_c = chunk.groupby(['STATE', 'DayOfWeek'])['Ratio_Total'].mean().reset_index()
        heatmap_chunks.append(heat_c)
        
    if not agg_chunks:
        return None, None
        
    agg_df = pd.concat(agg_chunks).groupby(['PROVNUM', 'STATE', 'CY_Qtr', 'IsWeekend']).mean().reset_index()
    heat_df = pd.concat(heatmap_chunks).groupby(['STATE', 'DayOfWeek']).mean().reset_index()
    
    return agg_df, heat_df

all_agg = []
all_heat = []

for qtr in QUARTERS:
    print(f"Processing {qtr}...")
    a, h = process_quarter(qtr)
    if a is not None:
        all_agg.append(a)
        all_heat.append(h)

final_agg = pd.concat(all_agg)
final_heat = pd.concat(all_heat).groupby(['STATE', 'DayOfWeek']).mean().reset_index()

# Consistency filter: Must have 10 quarters
qtr_counts = final_agg.groupby('PROVNUM')['CY_Qtr'].nunique()
consistent_facs = qtr_counts[qtr_counts == 10].index
final_agg = final_agg[final_agg['PROVNUM'].isin(consistent_facs)]

# Map Regions
final_agg['Region'] = final_agg['STATE'].map(STATE_TO_REGION)

# Save
final_agg.to_csv("/study/04-analysis/outputs/processed_staffing_agg.csv", index=False)
final_heat.to_csv("/study/04-analysis/outputs/heatmap_data.csv", index=False)

print("Data prep complete.")
