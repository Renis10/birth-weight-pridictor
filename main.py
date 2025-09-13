## 1. import flask
from flask import Flask, jsonify, render_template
import requests
#render_template >> use connect html template to falsk 
API_KEY = "47f1180bba0e420986f83acaf1234f3e"
url = "https://newsapi.org/v2/everything?q=tesla&from=2025-08-11&sortBy=publishedAt&apiKey=47f1180bba0e420986f83acaf1234f3e"
## 2. create flask  instance
app = Flask(__name__)

## 3. define function and route

@app.route('/api/news')
def get_news():
  response = requests.get(url)
  if response.status_code == 200:
    news_data = response.json()
    first_artical = news_data['articles'][0]
    author = first_artical['author']
    title = first_artical['title']

    output_data = {"Author" : author,
                  "title": title}
    return jsonify(output_data)
  
  else:
    return jsonify({"msg": "Invalid API key"})










# @app.route('/')
# def home():
#   return "Hello.."

# @app.route('/')
# def home_page():
#   name = 'Renis'
#   return render_template('index.html', name=name)

# @app.route('/', methods=['GET'])
# def home():
#   return "Hello World"

# @app.route('/', methods=['GET'])
# def form():
#   return render_template("form.html")

# @app.route('/form', methods=['POST'])
# def welcome():
#   return "We have received your information."


# @app.route('/about')
# def about():
#   data = """<h1>About Uss<h1>
#             <h2>About Us<h2>
#             <h3>hello bhaiya jiiiii<h3>"""
#   return data

# @app.route('/data')
# def data():
#   user_data = {"name":"Renis",
#                "Age": 23}
#   return jsonify(user_data)

# ## 4. trigger the flask app
if __name__ == '__main__':
  app.run(debug = True)