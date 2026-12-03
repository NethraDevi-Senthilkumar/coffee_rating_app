import os.path
from flask import Flask, make_response, redirect, render_template, request, url_for
import pandas as pd

app = Flask(__name__, template_folder="templates")
CSV_FILE = "coffees.csv"

# 1. Initialize CSV with coffee items if it doesn't exist yet
if not os.path.exists(CSV_FILE):
    structure = {
        "id": list(range(1,6)),
        "name": [
            "Ethiopian Yirgacheffe",
            "Sumatra Mandheling",
            "Cold Brew Nitro",
            "Vanilla Latte",
            "Mexican Chiapas",
        ],
        "description": [
            "Floral and citrusy light roast",
            "Earthy and full-bodied dark roast",
            "Smooth, creamy cold-steeped coffee",
            "Espresso with steamed milk and vanilla",
            "Nutty and balanced medium roast",
        ],
        "votes": 0,
    }
    df = pd.DataFrame(structure).set_index("id")
    df.to_csv(CSV_FILE)

# Load the CSV into a Pandas DataFrame
coffees_df = pd.read_csv(CSV_FILE).set_index("id")


# 2. Main route to display the list of coffees
@app.route("/")
def index():
    return render_template("index.html", coffees=coffees_df)


# 3. Vote route matching the tutorial's pattern + cookie protection
@app.route("/vote/<int:coffee_id>")
def vote(coffee_id):
    cookie_name = f"vote_{coffee_id}_cookie"

    # Check if the user has already voted for this coffee
    if request.cookies.get(cookie_name) is None:
        # Increment vote count and save back to CSV
        coffees_df.at[coffee_id, "votes"] += 1
        coffees_df.to_csv(CSV_FILE)

        # Redirect back to home and set a cookie
        response = make_response(redirect(url_for("index")))
        response.set_cookie(cookie_name, "voted")
        return response
    else:
        return "You have already voted for this coffee! <a href='/'>Go Back</a>"


if __name__ == "__main__":
    app.run(host="localhost", port=5000, debug=True)