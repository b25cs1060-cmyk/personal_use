import pandas as pd
df_raw_seats = pd.read_csv('dataset/raw_seat_matrix.csv')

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

df_filtered = df_raw_seats[df_raw_seats['Institute Name'].isin(target_iits)].copy()

categories = ['OPEN', 'OPEN-PwD', 'GEN-EWS', 'GEN-EWS-PwD', 'SC', 'SC-PwD', 'ST', 'ST-PwD', 'OBC-NCL', 'OBC-NCL-PwD']

df_melted = pd.melt(
    df_filtered,
    id_vars=['Institute Name', 'Program Name', 'Seat Pool'], 
    value_vars=categories,                                   
    var_name='category',                                     
    value_name='number_of_seats'                             
)


df_final = df_melted.rename(columns={
    'Institute Name': 'college_name',
    'Program Name': 'branch',
    'Seat Pool': 'gender'
})


df_final['year'] = 2024

df_final = df_final[df_final['number_of_seats'] > 0]

import os
os.makedirs('dataset', exist_ok=True)
df_final.to_csv('dataset/seat_matrix.csv', index=False)
