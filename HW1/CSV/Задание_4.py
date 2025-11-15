import pandas as pd

df_marks = pd.read_csv('all_mark.csv', encoding='utf-8')
df_marks['Средняя оценка'] = df_marks[['Математика', 'Физика', 'Химия']].mean(axis=1)
df_marks.to_csv('all_mark.csv', index=False)
print(df_marks.head())