from flask import Flask

app = Flask(__name__)

def hell():
    return "Hello"
