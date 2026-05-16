import pytest
from pages.login_page import LoginPage
from pages.TrainingManagement import TrainingManagementPage
from playwright.sync_api import sync_playwright

def test_login(page):
    login_page = LoginPage(page)
    login_page.goto("https://payv2.dev.adaptivegroups.asia/")
    login_page.fill(LoginPage.COMPANY_NAME, "sidco")
    page.wait_for_timeout(2000) 
    login_page.fill_and_blur(LoginPage.USER_NAME, "Ishwarya")
    page.wait_for_timeout(2000)
    login_page.fill_and_blur(LoginPage.PASSWORD, "Adaptive*123")
    page.wait_for_timeout(2000)
    login_page.click(LoginPage.LOGIN)
    page.wait_for_load_state("domcontentloaded")
    training_page = TrainingManagementPage(page)
    training_page.goto("https://payv2.dev.adaptivegroups.asia/PAY/Payroll/TrainingManagement/")
    page.wait_for_timeout(2000)
    training_page.click(TrainingManagementPage.CREATE_NEW_BUTTON, index=0)
    training_page.click(TrainingManagementPage.EMPLOYEE_NAME_INPUT, index=0)
    training_page.select_by_label(TrainingManagementPage.EMPLOYEE_NAME_INPUT, "EMP-0510-JITHAN")
    page.wait_for_timeout(2000)

