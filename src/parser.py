from bs4 import BeautifulSoup

def parse_jobs(html, keyword=None):
    soup = BeautifulSoup(html, "html.parser")
    jobs = []

    job_elements = soup.find_all("div", class_="card-content")

    for job in job_elements:
        title = job.find("h2", class_="title").text.strip()
        company = job.find("h3", class_="company").text.strip()
        location = job.find("p", class_="location").text.strip()
        link = job.find_all("a")[1]["href"]

        # 🔥 Filter logic
        if keyword:
            if keyword.lower() not in title.lower():
                continue

        jobs.append({
            "title": title,
            "company": company,
            "location": location,
            "link": link
        })

    return jobs