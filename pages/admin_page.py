from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Admin_page:
    def __init__(self,browser):
        self.driver=browser
        self.admin_tile_locator=(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer'] ")
        self.new_option_locator=(By.XPATH,"//a[@class='btn btn-rounded btn-danger']")
        self.user_name_in_new_option_locator=(By.CSS_SELECTOR, "input[name='username']")
        self.password_in_new_option_locator=(By.CSS_SELECTOR, "input[name='password']")
        self.drop_down_in_new_option_locator=(By.CSS_SELECTOR, "select[name='user_type']")
        self.select_dropdown_value_in_new_option_locator=(By.XPATH, "//button[@name='Create']")
        self.search_button_in_new_option_locator=(By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        self.username_in_search_option_locator=(By.CSS_SELECTOR, "input.form-control")
        self.user_type_drop_down_in_search_option_locator=(By.CSS_SELECTOR, "select[name='ut']")
        self.search_button_in_search_option_locator=(By.XPATH, "//button[@type='submit']")
        self.save_admin_users_information_result_locator=(By.XPATH,"//div[@class='alert alert-danger alert-dismissible']")
        self.search_admin_user_result_column1_locator=(By.XPATH,"//table[@class='table table-bordered table-hover table-sm']/tbody/tr[1]/td[1]")
        self.search_admin_user_result_column2_locator=(By.XPATH,"//table[@class='table table-bordered table-hover table-sm']/tbody/tr[1]/td[2]")
        self.search_admin_user_result_column3_locator=(By.XPATH,"//table[@class='table table-bordered table-hover table-sm']/tbody/tr[1]/td[3]")


    def click_admin_tile(self):
        self.driver.find_element(*self.admin_tile_locator).click()
    def click_new_option(self):
        self.driver.find_element(*self.new_option_locator).click()
    def enter_admin_users_information(self):
        self.driver.find_element(*self.user_name_in_new_option_locator).send_keys("aleena25")
        self.driver.find_element(*self.password_in_new_option_locator).send_keys("aleena19847")
        user_type_dropdown=self.driver.find_element(*self.drop_down_in_new_option_locator)
        select = Select(user_type_dropdown)
        select.select_by_value("staff")
        self.driver.find_element(*self.select_dropdown_value_in_new_option_locator).click()
    def click_search_option(self):
        self.driver.find_element(*self.search_button_in_new_option_locator).click()
    def search_user_information(self):
        self.driver.find_element(*self.username_in_search_option_locator).send_keys("aleena")
        user_type_dropdown = self.driver.find_element(*self.user_type_drop_down_in_search_option_locator)
        select = Select(user_type_dropdown)
        select.select_by_value("staff")
        self.driver.find_element(*self.search_button_in_search_option_locator).click()
    def save_result_of_admin_user_information(self):
        return self.driver.find_element(*self.save_admin_users_information_result_locator).text
    def search_result_of_admin_user_information(self):
        username=self.driver.find_element(*self.search_admin_user_result_column1_locator).text
        usertype=self.driver.find_element(*self.search_admin_user_result_column2_locator).text
        status=self.driver.find_element(*self.search_admin_user_result_column3_locator).text
        return [username,usertype,status]











