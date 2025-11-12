from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.whatmobile.com.pk/Tecno_Spark-40-Pro")
driver.maximize_window()

title = driver.find_element(By.CLASS_NAME,"google-anno-t")
price = driver.find_element(By.XPATH,'//*[@id="centerContainer"]/div/div[2]/div/div[3]')
description = driver.find_element(By.CLASS_NAME,"RowBG1")
comments = driver.find_elements(By.CLASS_NAME,'style5')
print("Title :",title.text)
print("Price :", price.text)
print("DEscription : ", description.text)
print("Comments :")
for i in comments:
    print(i.text)

    