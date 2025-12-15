import pandas as pd

df = pd.read_csv('marks.csv')

subject_columns = ['maths','physics','chemistry']
df['total'] = df[subject_columns].sum(axis=1)

df['average'] = df['total']/len(subject_columns)

df = df.sort_values(by='total',ascending=False)

df['rank'] = df['total'].rank(method='dense',ascending=False).astype(int)

df = df.reset_index(drop=True)

print(df[['rank','name','total','average']])