from PO.basePage import BasePage
from selenium.webdriver.common.by import By
from common.myTest import MyTest


class BaiduPage(BasePage):

    search_text = (By.ID, 'chat-textarea')
    search_button = (By.ID, 'chat-submit-button')

    def searchInput(self,content):
        self.by_find_element(*self.search_text).send_keys(content)

    def buttonClick(self):
        self.by_find_element(*self.search_button).click()

    def getPage(self):
        content = self.driver.page_source
        return content

if __name__ == '__main__':
    BaiduPage().searchInput('11')
    BaiduPage().buttonClick()
    print(BaiduPage().getPage())

