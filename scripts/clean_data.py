import pandas as pd

df = pd.read_csv('data/cleaned/raw_results.csv')

df.columns = df.columns.str.strip()

df.dropna(how='all', inplace=True)

def convert_time_to_seconds(time_str):
    try:
        minutes, seconds = time_str.split(':')
        return int(minutes) * 60 + float(seconds)
    except:
        return None

if 'LapTime' in df.columns:
    df['LapTimeSeconds'] = df['LapTime'].apply(convert_time_to_seconds)

df.to_csv('data/cleaned/cleaned_results.csv', index=False)

print(df.info())