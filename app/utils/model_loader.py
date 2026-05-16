import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

def charger_modele(df):
    features = ["nb_syllabes","longueur_mot","ton1_num","ton2_num"]
    mapping  = {"bas":0,"moyen":1,"haut":2}
    d = df.copy()
    d["ton1_num"] = d["ton1"].map(mapping).fillna(0)
    d["ton2_num"] = d["ton2"].map(mapping).fillna(0)
    le  = LabelEncoder()
    y   = le.fit_transform(d["niveau"])
    clf = DecisionTreeClassifier(
        criterion="entropy", max_depth=4,
        min_samples_leaf=5, random_state=42
    )
    clf.fit(d[features].values, y)
    return clf, le, features

def predire_niveau(clf, le, ton1, ton2, longueur, syllabes):
    mapping = {"bas":0,"moyen":1,"haut":2}
    X = np.array([[syllabes, longueur, mapping[ton1], mapping[ton2]]])
    return le.inverse_transform(clf.predict(X))[0]
