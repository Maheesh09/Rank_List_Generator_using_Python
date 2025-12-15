import pandas as pd

df = pd.read_csv('marks.csv')

subject_columns = ['maths','physics','chemistry']
df['total'] = df[subject_columns].sum(axis=1)

df['average'] = df['total']/len(subject_columns)

