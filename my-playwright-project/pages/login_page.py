from pages.base_page import BasePage

class LoginPage(BasePage):

    COMPANY_NAME = "input#CompanyName" 

    USER_NAME = "input[placeholder='Type Your User Name']"

    PASSWORD = "input[type='password']:visible"

    LOGIN = "input[value='Log In']"