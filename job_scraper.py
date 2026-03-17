import requests

def get_job_description(job_url):

    response = requests.get(job_url)
    data = response.json()

    description = data.get("description", "")

    return description