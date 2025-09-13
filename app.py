from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)

@app.route('/predict', methods= ['POST'])
def get_prediction():
    baby_data = request.get_json()
    baby_df = pd.DataFrame(baby_data)

    with open("model/model.pkl", "rb") as obj:
        mymodel = pickle.load(obj)

    prediction = mymodel.predict(baby_df)

    response = {"predict :" : prediction}
    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True)
