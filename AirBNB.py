import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

data = pd.read_csv('/Users/girishkumar/mypandasanddatascience/Airbnb_Open_Data.csv', low_memory=False)
#print(data.head(5))

data.columns


#print(data.columns)

data['last review'] = pd.to_datetime(data['last review'], errors='coerce')

data.fillna({'reviews per month': 0, 'last review': data['last review'].min()}, inplace=True)

data.dropna(subset=['NAME','host name'], inplace=True)

data['price'] = data['price'].replace('[\$,]', '', regex=True).astype(float)
data['service fee'] = data['service fee'].replace('[\$,]', '', regex=True).astype(float)

data.drop_duplicates(inplace=True)

plt.figure(figsize=(8, 5))
sns.countplot(x='room type', data=data , color='hotpink')
plt.title('Room Type Distribution')
plt.xlabel('Room Type')
plt.ylabel('Count')
plt.show()