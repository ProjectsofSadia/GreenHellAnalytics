import pandas as pd

df = pd.read_csv('data/cleaned/cleaned_results.csv')

df['PitStop'] = df['LapTimeSeconds'] > 700

if 'StartPos' in df.columns and 'FinishPos' in df.columns:
    df['PositionsGained'] = df['StartPos'] - df['FinishPos']

consistency = df.groupby('Team')['LapTimeSeconds'].std().reset_index()
consistency.columns = ['Team', 'ConsistencyScore']

consistency.to_csv('data/cleaned/team_consistency.csv', index=False)

df.to_csv('data/cleaned/final_dataset.csv', index=False)

print(df.head())