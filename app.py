from flask import Flask, render_template, request
from src.scraper import fetch_page
from src.parser import parse_jobs
from src.utils import save_to_csv

app = Flask(__name__)

URL = "https://realpython.github.io/fake-jobs/"

@app.route("/", methods=["GET", "POST"])
def index():
    jobs = []
    keyword = ""

    if request.method == "POST":
        keyword = request.form.get("keyword")

        html = fetch_page(URL)
        jobs = parse_jobs(html, keyword)

        save_to_csv(jobs)

    return render_template("index.html", jobs=jobs, keyword=keyword)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)