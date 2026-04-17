from flask import Flask
import calendar

application = Flask(__name__)

@application.route("/")
def days():
    days = list(calendar.day_name)
    return "<br>".join(days)

if __name__ == "__main__":
    application.run(debug=True)