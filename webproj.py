
'''
-Beautiful soup(when website use html and css),static access only
-Selenium(when website uses java,javascript )access ststic and dynamic,and is very good


pip install selenium,first access web browser and then 

'''

# from selenium import webdriver #used for accessing web browser
# from selenium.webdriver.common.by import By  # used for accessing websites and its elements.
# website = 'https://merolagani.com/LatestMarket.aspx'



# access web browser,use chrome,edge bcz safe
'''
driver = webdriver.Edge(),for edge
driver = webdriver.chrome(),for chrome

pandas to store dict in list,1D=series,2D=DataFrame

'''



'''
Beautiful Soup:
Beautiful Soup (bs4) is a Python library used to extract data from HTML and XML documents.
Think of it like this:
Website → HTML code
Beautiful Soup → Reads the HTML
You → Extract the data you want (title, price, links, etc.)


Selenium
Selenium is a browser automation tool.
It can:
Open Chrome
Click buttons
Fill forms
Scroll pages
Login to websites
Scrape dynamic content
Why Selenium?
Some websites load data using JavaScript.


Beautiful Soup cannot execute JavaScript.
Selenium opens a real browser and waits for JavaScript to load.

'''