import pandas as pd

print("Loading raw Kaggle data...")
df_raw = pd.read_csv('dataset/raw_josaa.csv')

target_iits = [
    "Indian Institute of Technology Bombay",
    "Indian Institute of Technology Delhi",
    "Indian Institute of Technology Madras",
    "Indian Institute of Technology Kanpur",
    "Indian Institute of Technology Kharagpur",
    "Indian Institute of Technology Roorkee",
    "Indian Institute of Technology Guwahati",
    "Indian Institute of Technology Jodhpur"
]

df_filtered = df_raw[df_raw['Institute'].isin(target_iits)].copy()


df_filtered = df_filtered.rename(columns={
    'Institute': 'college_name',
    'Academic_Program_Name': 'branch',
    'Seat_Type': 'category',
    'Gender': 'gender',
    'Opening_Rank': 'opening_rank',
    'Closing_Rank': 'closing_rank',
    'Year': 'year'
})


df_filtered['round'] = 6


print("Columns ready for database:", df_filtered.columns.tolist())


df_filtered.to_csv('dataset/josaa_ranks.csv', index=False)
print("Clean ranks file saved successfully!")