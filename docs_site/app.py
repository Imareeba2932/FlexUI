from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/concepts')
def concepts():
    return render_template('concepts.html')

@app.route('/installation')
def installation():
    return render_template('installation.html')

@app.route('/docs/button')
def button():
    return render_template('button.html')

@app.route('/docs/text')
def text():
    return render_template('text.html')

@app.route('/docs/input')
def input_docs():
    return render_template('input.html')

@app.route('/docs/card')
def card_docs():
    return render_template('card.html')

if __name__ == '__main__':
    print("🌐 FlexUI Documentation Site is running at http://localhost:8000")
    app.run(port=8000, debug=False)
