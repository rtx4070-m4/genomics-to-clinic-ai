
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

def train_model(path):

    df = pd.read_csv(path)

    X = df[['age','genetic_risk','drug_dose']]
    y = df['adverse_event']

    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

    model = RandomForestClassifier(n_estimators=200)
    model.fit(X_train,y_train)

    score = model.score(X_test,y_test)

    df['risk_probability'] = model.predict_proba(X)[:,1]

    return model, df, score
