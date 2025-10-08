import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from datetime import datetime
import random
import pandas as pd

service = Service("C:\Code\driver\msedgedriver.exe")
option = Options()

#網頁版的line需要安裝此擴充程式的crx檔才有辦法開啟，如果版本有更新，但安裝的版本是舊的會無法傳訊息，底下的textarea會自動消失

# crx下載方式:
# 1.找到擴充程式位置
# C:\Users\USER\AppData\Local\Google\Chrome\User Data\Default\Extensions\ophjlpahpchlmihnnnihgmmeilfjmjjc\3.7.1_0
# 2.用chrome管理擴充應用>封裝擴充應用功能
# 3.把新的版本放進C:\Code
# 4.修改匯入程式的版本


option.add_extension("C:\\Code\\3.7.1_0.crx")
#option.add_experimental_option('detach',True)

driver = webdriver.Edge(service=service,options=option)

driver.get('chrome-extension://ophjlpahpchlmihnnnihgmmeilfjmjjc/index.html#/')
#driver.maximize_window()


#Login
locator = (By.NAME,'email')
wait = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located(locator),
    'Element not found'
)
wait.send_keys('lifelink.svs@gmail.com')
#lifelink.svs@gmail.com
password = driver.find_element(By.NAME,'password')
password.send_keys('ll2979566')
#ll2979566


login_button = driver.find_element(By.CLASS_NAME,'button-module__text__sF0fb')
login_button.click()

#Go to the chat room
locator2 = (By.CLASS_NAME,'searchInput-module__input__ekGp7')

wait2 = WebDriverWait(driver,300).until(
    EC.presence_of_element_located(locator2),
    'Element not found'
)

#海安商圈chat room
driver.get('chrome-extension://ophjlpahpchlmihnnnihgmmeilfjmjjc/index.html#/chats/UQ13irKIGx2adGbeCpF4X2c2beCSMa5NAYqT9LLIc2yo')


#Send the message

#key word [0-22] hot keyword, [23-47] cold keyword
key_word = [

    '市集','市集活動','好玩的','親子活動','活動通','活動共享通','人潮','排隊','有空','優惠','預約',
    '活動','好玩','生活圈','通行證','海安居民','嗨ipass','ipass','店家即時通服務','即時通','快速通關',
    '紅綠燈','人流',
    '海安形象影片', '影片', '影音', '影片介紹', 'KOL','問卷調查', '問卷',
    '海安商圈官方社群', '社群', 'FB', 'IG', '官網',
    '里長', '里辦公室', '里辦公處', '府前里', '前草里', '藥王里', '五條港里',
    '遊程', '課程', '報名','虎爺', '踩街趣', '建城300'

            ]

locator3 = (By.CLASS_NAME,'text')
wait3 = WebDriverWait(driver,999).until(
    EC.presence_of_element_located(locator3),
    'Element not found'
)
#每天傳送130-170次
times = random.randint(130,180)
print('一共傳',times,'次訊息')

hot = 0
cold = 0

for n in range(times):

    interval = random.randint(60,180)
    interval2 = interval/60
    now = datetime.now()

    print('第',n,'次','間隔',interval2,'分鐘','傳送時間',now.strftime('%H:%M:%S'))
    
    #hot keyword
    if n %  11 != 0:
        list_number = random.randrange(22)
        hot = hot + 1

     #cold keyword
    elif n %  11 == 0:
        list_number = random.randint(23,47)
        cold = cold + 1
    wait3.send_keys(key_word[list_number])
    print(key_word[list_number])
    ActionChains(driver).key_down(Keys.ENTER).perform()
    time.sleep(interval)


#record to excel
existing = pd.read_excel('record.xlsx')

data = [now.strftime('%y-%m-%d %H:%M:%S'),times,hot,cold]

record = pd.DataFrame([data],columns=["發送時間","單次發送總則數","hot keyword","cold keyword"])

update =  pd.concat([existing,record], ignore_index=True)
print(record)

update.to_excel('record.xlsx',index=False)

#python main.py
