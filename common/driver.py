from selenium import webdriver
from common.readConfig import ReadConfig
from common.logs import logger
import time

class Driver():

    def __init__(self):
        self.browser =  ReadConfig().getOption('driver','browser')
        self.headless = ReadConfig().getOption('driver','is_headless')
        self.url = ReadConfig().getOption('driver','url')

    def startUp(self):
            if self.browser.lower() == 'chrome':
                options = webdriver.ChromeOptions()
                if self.headless.lower() == 'true':
                    options.add_argument('--headless')
                else:
                    options.add_argument('--start-maximized')
                    options.add_experimental_option('useAutomationExtension',False)
                    options.add_experimental_option("excludeSwitches",['enable-automation'])
                driver = webdriver.Chrome(options=options)
                driver.get(self.url)
                logger.debug('谷歌浏览器已成功启动')
                return driver
            else:
                return '目前只支持谷歌览器启动，请重新设置'



if __name__ == '__main__':
    driver = Driver().startUp()


