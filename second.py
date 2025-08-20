descr = '''🔥 Лазерная терапия “Жидкий лазер” 🔥
✨ Мгновенный эффект для вашей кожи! ✨

👉🏼 Безопасная коррекция и омоложение на структурном уровне.
👉🏼 Восстановление молодой архитектоники лица, соответствующей параметрам эстетического совершенства и привлекательности.
👉🏼 Мгновенная коррекция морщин: уменьшение от 30% до 100% уже с первой процедуры, в зависимости от состояния кожи.
👉🏼 Эффективно работает даже с глубокими морщинами.

Устраняет:
✅ Пигментацию
✅ Эластоз
✅ Атрофию
✅ Розацеа
✅ Купероз
✅ Атонию
✅ Акне и постакне
и многое другое!

Преимущества процедуры:
💥 Кожа становится гладкой и эластичной
💥 Формируется красивый тон с эффектом молодого сияния и свежести
👉🏼 Восстанавливается дермальный каркас кожи
👉🏼 Формируется правильная архитектоника
👉🏼 Коррекция эстетического рельефа с формированием «Контура Молодости»

Процедура:
🔹 Рекомендуется 6-8 сеансов с интервалом раз в неделю.
🔹 Поддерживающие сеансы — раз в месяц через 1,5-2 месяца.
🔹 Без инъекций, усиливает действие аппаратных процедур.
💬 Все вопросы в личные сообщения!

NEWGENETIC — французская профессиональная косметика с системой антиптозис.
✨ Результаты уже после 1-2 сеансов! ✨
'''
MAINARRAY=['b', 3, 'b', 0, 'b', 15, 'b', 47, 'i', 0, 'Супер омоложение и подтяжку лица без уколов', 'i', 1, 'Аппаратный массаж', 'b', 7, 'i', 2, 'i', 3, 'i', 6, 'i', 9, 'i', 11, 'Больше 10 лет', 'b', 8, 'i', 21, 's', 0, 'b', 11, 'd', 'i', 23, '2', 'd', 'i', 23, '0', 'd', 'i', 23, '0', 'd', 'i', 23, '0', 't', 0, descr, 'i', 30, '2', 'i', 30, '0', 'i', 30, '0', 'i', 30, '0', 'i', 33, '5', 'i', 35, 'При покупке абонемента', 'u','d', 'q']
MAINARRAY=['b', 3, 'i', 0, 'Лазерная терапия “Жидкий лазер”','d', 'b', 4, 'i', 1, 'Аппаратный массаж', 'b', 7, 'i', 2, 'i', 3, 'i', 6, 'i', 9, 'i', 11, 'Больше 10 лет', 'b', 8, 't', 0, descr, 'i', 28, '2', 'i', 28, '0', 'i', 28, '0', 'i', 28, '0', 'i', 31, '5', 'i', 33, 'При покупке абонемента', 'u', 'd', 'q']
from selenium import webdriver
import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options



counter = 0
path_to_profile = r"C:\Users\QWW\AppData\Roaming\Mozilla\Firefox\Profiles\bgr0hg1n.default-release"
firefox_options = Options()
firefox_options.add_argument("--profile")
firefox_options.add_argument(path_to_profile)
firefox_options.add_argument("-no-remote")

service = Service(executable_path=r'P:\DOWNLOADS\geckodriver-v0.35.0-win64(1)\geckodriver.exe')  # Укажите путь к geckodriver
browser = webdriver.Firefox(service=service, options=firefox_options)

pics= [r"C:\Users\QWW\Desktop\codes\python\sanya5000avito\photos\1\1.jpg",
r"C:\Users\QWW\Desktop\codes\python\sanya5000avito\photos\1\2.jpg",
r"C:\Users\QWW\Desktop\codes\python\sanya5000avito\photos\1\3.jpg",
r"C:\Users\QWW\Desktop\codes\python\sanya5000avito\photos\1\4.jpg",
r"C:\Users\QWW\Desktop\codes\python\sanya5000avito\photos\1\5.jpg"]

random.shuffle(pics)
picsPath = ""

for i in range(0,len(pics)-1):
    picsPath+=pics[i]+'\n'
picsPath+=pics[-1]

print(picsPath)

def rTime():
    rand = random.uniform(1,2)
    time.sleep(rand)
def delay():
    time.sleep(2)










    




    
    
def findButtons(counter):
    buttons = browser.find_elements(By.XPATH, '//button [@type="button"] ')
    for i in range(0,len(buttons)):
        print(str(i)+" "+buttons[i].accessible_name+" "+buttons[i].aria_role)
    choose = MAINARRAY[counter]
    counter+=1
    rTime()
    buttons[choose].click()
    return counter
def findInput(counter):
    inputs = browser.find_elements(By.XPATH, '//input')
    for i in range(0,len(inputs)):
        print(str(i)+" "+inputs[i].accessible_name+" "+inputs[i].aria_role)
    choose = MAINARRAY[counter]
    counter+=1
    rTime()
    if (inputs[choose].aria_role=="textbox"):
        print("Введи текст")
        enterText=MAINARRAY[counter]
        counter+=1
        rTime()
        inputs[choose].send_keys(enterText)
    elif (inputs[choose].aria_role=="checkbox"):
        
        browser.execute_script('document.getElementsByTagName(`input`)['+str(choose)+'].click();')
        
    elif (inputs[choose].aria_role=="radio"):
        browser.execute_script('document.getElementsByTagName(`input`)['+str(choose)+'].click();')  
    return counter  

def findTextArea(counter):
    textarea = browser.find_elements(By.XPATH, '//textarea')
    for i in range(0,len(textarea)):
        print(str(i)+" "+textarea[i].accessible_name+" "+textarea[i].aria_role)
    choose = MAINARRAY[counter]
    counter+=1
    rTime()
    textarea[choose].click()
    print("Введи текст")
    textarea[choose].clear()
    enterText=MAINARRAY[counter]
    
    rTime()
    textarea[choose].send_keys(enterText)
    return counter

def uploader():
    uploader = browser.find_element(By.XPATH, '//input [@type="file"]')
    uploader.send_keys(picsPath)
    

def findSelect(counter):
    selecter = browser.find_elements(By.XPATH, '//span [@data-marker="duration/select-text"]')
    for i in range(0,len(selecter)):
        print(str(i)+" "+selecter[i].accessible_name+" "+selecter[i].aria_role)
    choose = MAINARRAY[counter]
    counter+=1
    selecter[choose].click()
    return counter



for i in range(0,30):
    picsPath = ""
    random.shuffle(pics)
    for i in range(0,len(pics)-1):
        picsPath+=pics[i]+'\n'
    picsPath+=pics[-1]

    print(picsPath)
    counter=0
    key = 1
    browser.get("https://www.avito.ru/additem")
    while(key!="q"):
        key = MAINARRAY[counter]
        counter+=1
        rTime()
        print("что ищем? b-buttons / i-inputs /t-textarea /u-загрузить фотки")
        if (key=="b"):
            counter = findButtons(counter)
        elif(key=="i"):
            counter = findInput(counter)
        elif(key=="t"):
            counter = findTextArea(counter)
        elif(key=="u"):
            uploader()
        elif(key=="d"):
            delay()
        elif(key=="s"):
            counter=findSelect(counter)
    
print(MAINARRAY)
print("THE END")
time.sleep(1000)