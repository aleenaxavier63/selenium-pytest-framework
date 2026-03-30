import time

import pytest

from constants import constant
from pages.home_page import Home_page
from pages.login_page import Login_Page
from pages.news_page import News_Page
from utilities.excelutility import ExcelUtility
from selenium.webdriver.common.by import By


class TestNews:
    def test_verify_opening_news_tile(self,browser_instance):
        self.driver=browser_instance
        self.driver.maximize_window()
        #loginto grocery app using valid user name and password
        # excel_utility=ExcelUtility(r"E:\Selenium\Selenium notes\TestData.xlsx")
        excel_utility = ExcelUtility(constant.file_path)
        username=excel_utility.get_string_data(2,1,"LoginPage")
        password=excel_utility.get_string_data(2,2,"LoginPage")
        #locate username and password field and send username and password
        # self.driver.find_element(By.CSS_SELECTOR,"input.form-control").send_keys(username)
        # self.driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys(password)
        # time.sleep(2)
        #login
        # self.driver.find_element(By.CSS_SELECTOR,".btn.btn-dark.btn-block").click()
        # time.sleep(2)
        #locate and click on manage news tile
        # manage_news_tile=self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news']")
        # manage_news_tile.click()
        # time.sleep(2)
        # home_link=self.driver.find_element(By.XPATH,"//a[text()='Home']")
        # home_link.click()
        login_page=Login_Page(self.driver)
        # news_page = News_Page(self.driver)
        # home_page = Home_page(self.driver)

        login_page.enter_username(username).enter_password(password).click_login().click_on_manage_news_tile().click_on_home_link()
        # login_page.enter_password(password)
        # login_page.click_login()

        # home_page.click_on_manage_news_tile()
        # news_page.click_on_home_link()

        #assertion
        actual_url=self.driver.current_url
        assert actual_url=="https://groceryapp.uniqassosiates.com/admin/home"

    @pytest.mark.parametrize("news_info",["Market Hits Record High", "Heavy Rain Disrupt City", "Fuel Price Rises Again"])
    def test_verify_entering_news(self,browser_instance,news_info):
        self.driver=browser_instance
        self.driver.maximize_window()
        #loginto grocery app using valid user name and password
        # excel_utility=ExcelUtility(r"E:\Selenium\Selenium notes\TestData.xlsx")
        excel_utility = ExcelUtility(constant.file_path)
        username=excel_utility.get_string_data(2,1,"LoginPage")
        password=excel_utility.get_string_data(2,2,"LoginPage")
        #locate username and password field and send username and password
        # self.driver.find_element(By.CSS_SELECTOR,"input.form-control").send_keys(username)
        # self.driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']").send_keys(password)
        # time.sleep(2)
        #login
        # self.driver.find_element(By.CSS_SELECTOR,".btn.btn-dark.btn-block").click()
        # time.sleep(2)
        #locate and click on manage news tile
        # manage_news_tile=self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news']")
        # manage_news_tile.click()
        # time.sleep(2)
        # new_option=self.driver.find_element(By.CSS_SELECTOR,".btn.btn-rounded.btn-danger")
        # new_option.click()
        # time.sleep(2)
        # enter_news=self.driver.find_element(By.XPATH,"//textarea[@id='news']")
        # enter_news.send_keys("India won T20 World Cup")
        # time.sleep(2)
        # save=self.driver.find_element(By.CSS_SELECTOR,"button[name='create']")
        # save.click()
        # time.sleep(2)
        login_page = Login_Page(self.driver)
        news_page = News_Page(self.driver)
        # home_page = Home_page(self.driver)

        # login_page.enter_username(username)
        # login_page.enter_password(password)
        # login_page.click_login()
        login_page.enter_username(username).enter_password(password).click_login().click_on_manage_news_tile().click_on_news_option().enter_news(news_info).save_news()

        # home_page.click_on_manage_news_tile()
        # news_page.click_on_news_option()
        # news_page.enter_news(news_info)
        # news_page.save_news()

        #assertion
        #actual_result=self.driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']")
        actual_result=news_page.display_of_success_message()
        assert 'News Created Successfully' in actual_result


    @pytest.mark.parametrize("news_info",["Market Hits Record High","Heavy Rain Disrupt City","Fuel Price Rises Again"])
    def test_verify_search_news(self,browser_instance,news_info):
        self.driver=browser_instance
        self.driver.maximize_window()
        # loginto grocery app using valid user name and password
        # excel_utility = ExcelUtility(r"E:\Selenium\Selenium notes\TestData.xlsx")
        excel_utility = ExcelUtility(constant.file_path)
        username = excel_utility.get_string_data(2, 1, "LoginPage")
        password = excel_utility.get_string_data(2, 2, "LoginPage")
        # # locate username and password field and send username and password
        # self.driver.find_element(By.CSS_SELECTOR, "input.form-control").send_keys(username)
        # self.driver.find_element(By.CSS_SELECTOR, "input[placeholder='Password']").send_keys(password)
        # time.sleep(2)
        # # login
        # self.driver.find_element(By.CSS_SELECTOR, ".btn.btn-dark.btn-block").click()
        # time.sleep(2)
        # locate and click on manage news tile
        # manage_news_tile = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news']")
        # manage_news_tile.click()
        # time.sleep(2)
        # search_option=self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-primary']")
        # search_option.click()
        # time.sleep(2)
        # news_search_field=self.driver.find_element(By.XPATH,"//input[@class='form-control']")
        # news_search_field.send_keys("India won T20 World Cup")
        # search_button=self.driver.find_element(By.CSS_SELECTOR,".btn.btn-danger.btn-fix")
        # search_button.click()
        login_page = Login_Page(self.driver)
        news_page = News_Page(self.driver)
        # home_page = Home_page(self.driver)

        login_page.enter_username(username).enter_password(password).click_login().click_on_manage_news_tile().search_news_option().enter_news_for_search(news_info).search_news()
        # login_page.enter_username(username)
        # login_page.enter_password(password)
        # login_page.click_login()
        #
        # home_page.click_on_manage_news_tile()
        # news_page.search_news_option()
        # news_page.enter_news_for_search(news_info)
        # news_page.search_news()

        #assertion
        #actual_result=self.driver.find_element(By.XPATH,"//table[@class='table table-bordered table-hover table-sm']/tbody/tr[1]/td[1]").text
        actual_result=news_page.search_result_of_news()
        expected_result=["Market Hits Record High","Heavy Rain Disrupt City","Fuel Price Rises Again"]
        assert actual_result in expected_result










