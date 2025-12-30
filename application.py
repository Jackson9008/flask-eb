from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return "Aplicação Python rodando no Elastic Beanstalk 🚀"

if __name__ == "__main__":
    application.run()

