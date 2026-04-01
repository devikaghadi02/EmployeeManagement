import pandas as pd

df = pd.read_csv('data/f1_laps_raw.csv')

print('--- Shape ---')
print(df.shape)

print()
print('--- Pit laps vs Non-pit laps ---')
pit_laps = df['PitOutTime'].notna().sum()
total = len(df)
print(f'Pit laps: {pit_laps}')
print(f'Non-pit laps: {total - pit_laps}')
print(f'Pit percentage: {round(pit_laps/total*100, 2)}%')

print()
print('--- Null counts for key columns ---')
cols = ['LapTime', 'TyreLife', 'Compound', 'Position']
print(df[cols].isnull().sum())

print()
print('--- Compounds in dataset ---')
print(df['Compound'].value_counts())