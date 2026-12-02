from flask import Flask

app = Flask(__name__)


@app.route('/')
def kontab_home():
    return 'Welcome on Kontab!'


if __name__ == '__main__':
    app.run()
