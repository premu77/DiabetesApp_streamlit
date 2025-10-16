import joblib

def predict_diabetes(input):
    model = joblib.load('saved/Dmodel_diabetes.pkl')
    result = model.predict(input)
    return result

