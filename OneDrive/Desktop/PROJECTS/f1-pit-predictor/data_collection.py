import fastf1
import pandas as pd

#pointing fastf1 to the cache folder
fastf1.Cache.enable_cache('cache')

all_laps=[]

races = [
    (2022, 'Bahrain'),(2022, ' Monaco'),(2022, 'Silverstone'),
    (2023, 'Bahrain'),(2023, 'Monaco'),(2023, 'Monza'),
    (2024,'Bahrain'),(2024,'Monaco'),
]

for year, gp in races:
    print(f"Loading {year} {gp} ...")
    session = fastf1.get_session(year,gp, 'R')
    session.load()
    laps = session.laps.copy()
    laps['Year'] =  year
    laps['GP'] = gp
    all_laps.append(laps)
    print(f"Done - {len(laps)} laps loaded")

df = pd.concat(all_laps, ignore_index=True)
df.to_csv('data/f1_laps_raw.csv', index=False)

print(f"Saved! Total rows: {len(df)}")


