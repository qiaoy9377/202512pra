from common.driver import Driver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from common.myTest import MyTest

class BasePage():

    def __init__(self):
        self.driver = Driver().startUp()

    def by_find_element(self,*items):
        '''
        延时定位元素，不用每个都设置等待时间
        :param items:元素定位方法
        :return:延时定位单个元素
        '''
        element = WebDriverWait(self.driver,10,0.5).until(expected_conditions.visibility_of_element_located(items))
        return element

    def by_find_elements(self,*items):
        '''
        延时定位多个元素，不用每个元素都设置等待时间
        :param items: 元素定位方法
        :return: 延时定位多个元素
        '''
        elements = WebDriverWait(self.driver,10,0.5).until(expected_conditions.visibility_of_all_elements_located(items))
        return elements
