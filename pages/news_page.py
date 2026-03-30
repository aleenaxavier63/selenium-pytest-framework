import time

from selenium.webdriver.common.by import By

# from pages.home_page import Home_page
from utilities.wait_utility import Wait_Utility


class News_Page:
    def __init__(self,driver):
        self.driver=driver
        self.wait_utility = Wait_Utility()
        # self.manage_news_tile_locator=(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news']")
        self.home_link_locator=(By.XPATH, "//a[text()='Home']")
        self.new_option_locator=(By.CSS_SELECTOR, ".btn.btn-rounded.btn-danger")
        self.enter_news_locator=(By.XPATH, "//textarea[@id='news']")
        self.save_news_locator=(By.CSS_SELECTOR, "button[name='create']")
        self.search_news_option_locator=(By.XPATH,"//a[@class='btn btn-rounded btn-primary']")
        self.enter_news_for_search_locator=(By.XPATH, "//input[@class='form-control']")
        self.search_news_locator=(By.CSS_SELECTOR, ".btn.btn-danger.btn-fix")
        self.display_of_success_message_locator=(By.XPATH,"//div[@class='alert alert-success alert-dismissible']")
        self.search_result_of_news_locator=(By.XPATH, "//table[@class='table table-bordered table-hover table-sm']/tbody/tr[1]/td[1]")

    # def click_on_manage_news_tile(self):
    #     self.driver.find_element(*self.manage_news_tile_locator).click()
    def click_on_home_link(self):
        from pages.home_page import Home_page
        self.driver.find_element(*self.home_link_locator).click()
        return Home_page(self.driver)
    def click_on_news_option(self):
        self.driver.find_element(*self.new_option_locator).click()
        return self
    def enter_news(self,message):
        self.driver.find_element(*self.enter_news_locator).send_keys(message)
        return self
    def save_news(self):
        self.driver.find_element(*self.save_news_locator).click()
        return self
    def search_news_option(self):
        self.driver.find_element(*self.search_news_option_locator).click()
        return self
    def enter_news_for_search(self,message):
        self.driver.find_element(*self.enter_news_for_search_locator).send_keys(message)
        return self
    def search_news(self):
        #explicit wait
        self.wait_utility.wait_until_clickable(self.driver, self.search_news_locator)
        self.driver.find_element(*self.search_news_locator).click()
        return self
    #assertion functions
    def display_of_success_message(self):
        return self.driver.find_element(*self.display_of_success_message_locator).text
    def search_result_of_news(self):
        return self.driver.find_element(*self.search_result_of_news_locator).text











