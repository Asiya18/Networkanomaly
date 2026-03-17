from sklearn.ensemble import IsolationForest

def train_model(df):
    model = IsolationForest(contamination=0.2)

    df_numeric = df[['len']]
    model.fit(df_numeric)

    df['anomaly'] = model.predict(df_numeric)

    return df