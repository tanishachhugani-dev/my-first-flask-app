from flask import Flask

# Create a Flask web application instance
app = Flask(__name__)

# Define a route for the homepage
@app.route('/')
def hello_world():
    return 'Hello, World!'

# This part runs the app only when the file is executed directly
if __name__ == '__main__':
    app.run(debug=True)
