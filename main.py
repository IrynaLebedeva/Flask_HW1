from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_flask():  # put application's code here
    return 'Hello, Flask!'

@app.route('/user/<name>')
def hello_user(name):  # put application's code here
    return f'Hello, {name}!'


if __name__ == '__main__':
    app.run()
