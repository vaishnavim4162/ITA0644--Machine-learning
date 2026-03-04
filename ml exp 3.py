import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

# Dataset
data = {
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast',
                'Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
    'Temperature': ['Hot','Hot','Hot','Mild','Cool','Cool','Cool',
                    'Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
    'Humidity': ['High','High','High','High','Normal','Normal','Normal',
                 'High','Normal','Normal','Normal','High','Normal','High'],
    'Wind': ['Weak','Strong','Weak','Weak','Weak','Strong','Strong',
             'Weak','Weak','Weak','Strong','Strong','Weak','Strong'],
    'Play': ['No','No','Yes','Yes','Yes','No','Yes',
             'No','Yes','Yes','Yes','Yes','Yes','No']
}

df = pd.DataFrame(data)

# Label Encoders
le_outlook = LabelEncoder()
le_temp = LabelEncoder()
le_humidity = LabelEncoder()
le_wind = LabelEncoder()
le_play = LabelEncoder()

df['Outlook'] = le_outlook.fit_transform(df['Outlook'])
df['Temperature'] = le_temp.fit_transform(df['Temperature'])
df['Humidity'] = le_humidity.fit_transform(df['Humidity'])
df['Wind'] = le_wind.fit_transform(df['Wind'])
df['Play'] = le_play.fit_transform(df['Play'])

# Train model
X = df[['Outlook','Temperature','Humidity','Wind']]
y = df['Play']

model = DecisionTreeClassifier(criterion="entropy")
model.fit(X, y)

# Take user input
print("\nEnter new sample details:")

outlook = input("Outlook (Sunny/Rain/Overcast): ").capitalize()
temperature = input("Temperature (Hot/Mild/Cool): ").capitalize()
humidity = input("Humidity (High/Normal): ").capitalize()
wind = input("Wind (Weak/Strong): ").capitalize()

# Encode safely
try:
    new_sample = pd.DataFrame({
        'Outlook': le_outlook.transform([outlook]),
        'Temperature': le_temp.transform([temperature]),
        'Humidity': le_humidity.transform([humidity]),
        'Wind': le_wind.transform([wind])
    })

    prediction = model.predict(new_sample)

    if prediction[0] == 1:
        print("\nPrediction: Play = Yes")
    else:
        print("\nPrediction: Play = No")

except ValueError:
    print("\nInvalid input! Please enter values exactly as shown.")
