import csv

def save_to_csv(data, filename="data/jobs.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "company", "location", "link"])
        writer.writeheader()
        writer.writerows(data)