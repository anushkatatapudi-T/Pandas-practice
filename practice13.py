import pandas as pd

df = pd.DataFrame({
    'name': ['Anu', 'Ravi', 'Priya', 'Rahul', 'Sneha',
             'Ajay', 'Kiran', 'Maya', 'Teja', 'Riya'],
    'marks': [90, 45, 85, 65, 95, 40, 70, 88, 55, 92],
    'language': ['Python', 'Java', 'Python', 'Java', 'Python',
                 'C++', 'C++', 'Java', 'Python', 'C++'],
    'age': [19, 20, 18, 21, 19, 20, 18, 21, 19, 20],
    'city': ['Hyd', 'Chennai', 'Hyd', 'Mumbai', 'Chennai',
             'Hyd', 'Mumbai', 'Hyd', 'Chennai', 'Mumbai']
})

print(df)
city_language_avg = df.pivot_table(
    index='language',
    columns='city',
    values='marks',
    aggfunc='mean'
)

print(city_language_avg)

df['language_avg']=df.groupby('language')['marks'].transform('mean')
print(df['language_avg'])


m = df['marks'] > df['language_avg']
above_avg = df.loc[m,['name','language','marks','language_avg']].round(2)
print(above_avg)

df['rank'] = df['marks'].rank(ascending=False).round()
print(df[['name','marks','rank']])

language_percentage = df['language'].value_counts(normalize=True)*100
print(language_percentage)