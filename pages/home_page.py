from selenium.webdriver.common.by import By

from pages.admin_page import Admin_page
from pages.login_page import Login_Page
from pages.news_page import News_Page
from utilities.wait_utility import Wait_Utility


class Home_page:
    def __init__(self,browser):
        self.driver=browser
        self.wait_utility = Wait_Utility()
        self.admin_locator=By.XPATH, "//a[@data-toggle='dropdown']"
        self.logout_locator=By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/logout']"
        self.admin_tile_locator = (By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer'] ")
        self.manage_news_tile_locator = (By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news']")

    def click_admin(self):
        # locate Admin
        self.driver.find_element(*self.admin_locator).click()
        return self

    def click_logout(self):
        #explicit wait
        self.wait_utility.wait_until_clickable(self.driver,self.logout_locator)
        self.driver.find_element(*self.logout_locator).click()
        return Login_Page(self.driver)

    def click_admin_tile(self):
        self.driver.find_element(*self.admin_tile_locator).click()
        return Admin_page(self.driver)

    def click_on_manage_news_tile(self):
        from pages.news_page import News_Page
        self.driver.find_element(*self.manage_news_tile_locator).click()
        return News_Page(self.driver)
