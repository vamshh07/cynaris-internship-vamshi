import json
import requests

url = 'http://127.0.0.1:8000/iris_prediction'

input_data_for_model = {
    'SepalLength': 5.1,
    'SepalWidth': 3.5,
    'PetalLength': 1.4,
    'PetalWidth': 0.2
}

input_json = json.dumps(input_data_for_model)

response = requests.post(url, json=input_data_for_model)

print(response.text)