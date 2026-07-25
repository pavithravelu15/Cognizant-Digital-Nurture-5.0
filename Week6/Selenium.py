from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://example.com")

print("Title:", driver.title)

heading = driver.find_element(By.TAG_NAME, "h1")
print("Heading:", heading.text)

driver.quit()