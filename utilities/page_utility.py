from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Page_Utility:
    def staff_select(self,element):
        # username_filed = self.driver.find_element(By.CSS_SELECTOR, "input.form-control")
        # username_filed.send_keys("aleena")
        # user_type_dropdown = self.driver.find_element(By.CSS_SELECTOR, "select[name='ut']")
        select = Select(element)
        select.select_by_value("staff")


