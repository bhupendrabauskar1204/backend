from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def get_job_description(url):

    options = webdriver.ChromeOptions()
    options.add_argument("--headless")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(url)

    time.sleep(5)

    try:
        description = driver.find_element(
            By.CLASS_NAME,
            "show-more-less-html__markup"
        ).text
    except:
        description = "Job description not found"

    driver.quit()

    return description