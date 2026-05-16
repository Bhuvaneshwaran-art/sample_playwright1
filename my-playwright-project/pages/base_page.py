class BasePage:

    def __init__(self, page):
        self.page = page

    def goto(self, url):
        self.page.goto(url)

    def click(self, locator, index=0):
        self.page.locator(locator).nth(index).click()

    

    def fill(self, locator, value):
        self.page.fill(locator, value)

    def fill_and_blur(self, locator, value):
        """Fill a field and tab away to trigger blur/change events."""
        self.page.fill(locator, value)
        self.page.locator(locator).press("Tab")

    def wait_for_visible(self, locator, timeout=10000):
        self.page.wait_for_selector(locator, state="visible", timeout=timeout)

    def get_text(self, locator):
        return self.page.text_content(locator)
    


