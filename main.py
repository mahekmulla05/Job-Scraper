from src.scraper import fetch_page
from src.parser import parse_jobs
from src.utils import save_to_csv

url = "https://realpython.github.io/fake-jobs/"

keyword = input("Enter keyword to filter jobs (or press Enter to skip): ")

html = fetch_page(url)
jobs = parse_jobs(html, keyword)

for job in jobs:
    print(job)

save_to_csv(jobs)

print(f"\nSaved {len(jobs)} jobs to CSV.")