from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import json

app = FastAPI()

class model_input(BaseModel):
    SepalLength: float
    SepalWidth: float
    PetalLength: float
    PetalWidth: float

# Loading the saved model
iris_model = joblib.load("week4/iris_model_joblib.pkl")

@app.post('/iris_prediction')
def iris_pred(input_parameters: model_input):

    input_data = input_parameters.json()
    input_dictionary = json.loads(input_data)

    sepal_length = input_dictionary['SepalLength']
    sepal_width = input_dictionary['SepalWidth']
    petal_length = input_dictionary['PetalLength']
    petal_width = input_dictionary['PetalWidth']

    input_list = [sepal_length, sepal_width, petal_length, petal_width]

    prediction = iris_model.predict([input_list])

    return int(prediction[0])