import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow import keras
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import pickle

def train_model():
    df = pd.read_csv(r"C:\Users\bkg\Downloads\financial_reports.csv")

    # Normalisation des noms
    df.columns = df.columns.str.strip().str.lower()

    # FEATURES réelles du dataset
    X = df[
        [
            'football',
            'mens_basketball',
            'womens_basketball',
            'other_sports',
            'non_program_specific',
            'total'
        ]
    ]

    # TARGET réelle
    y = df['rev_cat']

    # Encodage de la cible
    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=42
    )

    # Scaling
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Sauvegarde
    pickle.dump(scaler, open("scaler.pkl", "wb"))
    pickle.dump(encoder, open("encoder.pkl", "wb"))

    # Modèle
    model = keras.Sequential([
        keras.layers.Dense(32, activation="relu", input_shape=(X_train.shape[1],)),
        keras.layers.Dense(16, activation="relu"),
        keras.layers.Dense(len(np.unique(y_encoded)), activation="softmax")
    ])

    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    model.fit(X_train, y_train, epochs=3, batch_size=8, validation_split=0.1)

    model.save("model.h5")
    print("✅ Modèle entraîné et sauvegardé avec succès")

if __name__ == "__main__":
    train_model()
