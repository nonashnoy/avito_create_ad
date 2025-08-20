from selenium import webdriver
import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import Select
import config

pics= config.pics
MAINARRAY=[]

random.shuffle(pics)
picsPath = ""
for i in range(0,len(pics)-1):
    picsPath+=pics[i]+'\n'
picsPath+=pics[-1]
print(picsPath)
path_to_profile = r"C:\Users\QWW\AppData\Roaming\Mozilla\Firefox\Profiles\bgr0hg1n.default-release"
def rTime():
    rand = random.uniform(5,8)
    time.sleep(rand)

firefox_options = Options()
firefox_options.add_argument("--profile")
firefox_options.add_argument(path_to_profile)
firefox_options.add_argument("-no-remote")

MAINARRAY = []

service = Service(executable_path=r'P:\DOWNLOADS\geckodriver-v0.35.0-win64(1)\geckodriver.exe')  # Укажите путь к geckodriver
browser = webdriver.Firefox(service=service, options=firefox_options)


browser.get("https://www.avito.ru/additem")

def findButtons():
    buttons = browser.find_elements(By.XPATH, '//button [@type="button"] ')
    for i in range(0,len(buttons)):
        print(str(i)+" "+buttons[i].accessible_name+" "+buttons[i].aria_role)
    choose = int(input())
    MAINARRAY.append(choose)
    buttons[choose].click()

def findInput():
    inputs = browser.find_elements(By.XPATH, '//input')
    for i in range(0,len(inputs)):
        print(str(i)+" "+inputs[i].accessible_name+" "+inputs[i].aria_role)
    choose = int(input())
    MAINARRAY.append(choose)
    if (inputs[choose].aria_role=="textbox"):
        print("Введи текст")
        enterText=str(input())
        MAINARRAY.append(enterText)
        inputs[choose].send_keys(enterText)

    elif (inputs[choose].aria_role=="checkbox"):
        
        browser.execute_script('document.getElementsByTagName(`input`)['+str(choose)+'].click();')
        
    elif (inputs[choose].aria_role=="radio"):
        browser.execute_script('document.getElementsByTagName(`input`)['+str(choose)+'].click();')  
        
def findTextArea():
    textarea = browser.find_elements(By.XPATH, '//textarea')
    for i in range(0,len(textarea)):
        print(str(i)+" "+textarea[i].accessible_name+" "+textarea[i].aria_role)
    choose = int(input())
    MAINARRAY.append(choose)
    textarea[choose].click()
    print("Введи текст")
    textarea[choose].clear()
    enterText=str(input())
    MAINARRAY.append(enterText)
    textarea[choose].send_keys(enterText)

def uploader():
    uploader = browser.find_element(By.XPATH, '//input [@type="file"]')
    uploader.send_keys(picsPath)

def findSelect():
    selecter = browser.find_elements(By.XPATH, '//span [@data-marker="duration/select-text"]')
    for i in range(0,len(selecter)):
        print(str(i)+" "+selecter[i].accessible_name+" "+selecter[i].aria_role)
    choose = int(input())
    MAINARRAY.append(choose)
    selecter[choose].click()

key = 1
while(key!="q"):
    
    print("b-buttons / i-inputs /t-textarea /u-загрузить фотки /s-select")
    key=str(input())
    MAINARRAY.append(key)
    if (key=="b"):
        findButtons()
    elif(key=="i"):
        findInput()
    elif(key=="t"):
        findTextArea()
    elif(key=="u"):
        uploader()
    elif(key=="s"):
        findSelect()

print(MAINARRAY)
print("THE END")
time.sleep(1000)
