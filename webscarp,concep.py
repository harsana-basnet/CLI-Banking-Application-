'''
question:Web Scraping + Database + File Operations: Scrape data, store it in SQL, & export to CSV/JSON



from selenium import webdriver #used for accessing web browser
from selenium.webdriver.common.by import By  # used for accessing     websites and its elements.,By to access element

website = 'https://merolagani.com/LatestMarket.aspx'

driver = webdriver.Edge()

driver.get(website)

table_body = driver.find_element(By.TAG_NAME, 'tbody')

data_row = table_body.find_elements(By.TAG_NAME, 'tr')

for data in data_row:
    columns = data.find_elements(By.TAG_NAME, 'td')
    
    for col in columns:
        print(col.text)

        
symbol_col = []
ltp_col =[]
change_col = []
open_col = []
high_col=[]
low_col =[]
qty_col=[]
pclose_col=[]
diff_col=[]



for data in data_row:
    columns = data.find_elements(By.TAG_NAME, 'td')

    if len(columns) < 9:
        continue


    symbol_col.append(columns[0].text)
    ltp_col.append(columns[1].text) 
    change_col.append(columns[2].text) 
    open_col.append(columns[3].text) 
    high_col.append(columns[4].text)
    low_col.append(columns[5].text) 
    qty_col.append(columns[6].text)
    pclose_col.append(columns[7].text)
    diff_col.append(columns[8].text)    
          

data = {
    'symbol' :symbol_col,
    'LTP' : ltp_col,
    '% Change' : change_col,
    'Open':open_col,
    'High':high_col,
    'low':low_col,
    'Qty':qty_col,
    'Pclose':pclose_col,
    'Diff':diff_col
}


driver.quit()

import pandas as pd

df = pd.DataFrame(data)
df

df.to_csv('share_market.csv',index = False)
'''