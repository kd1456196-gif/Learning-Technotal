from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!', '#', '$', '&', '*', '-']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    password = []
    for i in range(int(data['letters'])):
        password.append(random.choice(letters))
    for i in range(int(data['numbers'])):
        password.append(random.choice(numbers))
    for i in range(int(data['symbols'])):
        password.append(random.choice(symbols))
    random.shuffle(password)
    return jsonify(password=''.join(password))

if __name__ == '__main__':
    app.run(debug=True)
