from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Mon premier site</title>
    </head>
    <body style="background-color:lightblue; text-align:center;">
        <h1>Bienvenue sur mon site !</h1>
        <h2>Projet Python</h2>
        <p>Ceci est mon premier site créé avec Python.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)