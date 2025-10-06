import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

#Read training data from D1 (has DC column)
df1 = pd.read_csv("D1.csv")
features = ['solarRadiation','uvHigh','winddirAvg','humidityHigh','humidityLow','humidityAvg','qcStatus',
            'tempHigh','tempLow','tempAvg','windspeedHigh','windgustLow','windspeedAvg','dewptHigh',
            'dewptLow','dewptAvg','windchillHigh','windchillAvg','heatindexHigh','heatindexLow',
            'heatindexAvg','pressureMax','pressureMin','pressureTrend','precipRate','precipTotal']

#Prepare training set
X_train = df1[features]
y_train = df1['DC']

#Read prediction data
df2 = pd.read_csv("D2.csv")
X_pred = df2[features]

#Standardize features (fit -> training, transform -> both)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_pred_scaled = scaler.transform(X_pred)

#Train model using Linear Regression model
model = LinearRegression()
model.fit(X_train_scaled, y_train)

#Predict DC for D2 CSV file
y_pred = model.predict(X_pred_scaled)

#Write predictions to answer.txt
with open("answer.txt", "w") as f:
    for value in y_pred:
        f.write(f"{value}\n")