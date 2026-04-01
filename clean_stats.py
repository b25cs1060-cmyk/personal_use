import pandas as pd

df_raw_stats = pd.read_excel('dataset/ENGINEERING COLLEGE.xlsx')
print("The columns in this Excel file are:", df_raw_stats.columns.tolist())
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


df_filtered = df_raw_stats[df_raw_stats['College'].isin(target_iits)].copy()

df_final = df_filtered.rename(columns={
    'College': 'college_name',
    'Average Salary': 'median_placement_lakhs', 
    'Fees': 'fee_4_years_lakhs',
    'Quality of Food': 'food_rating' 
})

df_final['branch'] = 'Overall'


columns_to_keep = ['college_name', 'branch', 'fee_4_years_lakhs', 'median_placement_lakhs', 'food_rating']


available_columns = [col for col in columns_to_keep if col in df_final.columns]
df_final = df_final[available_columns]

df_final.to_csv('dataset/fees_placements.csv', index=False)
