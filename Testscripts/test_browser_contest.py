#Browser-represents the actual instance,launched by playwright(Chromium,firefox,webkit)
#Using browser we can select browser,launch browser,can set visibility

#Browser context- It represent an isolate browser session inside a browser (eg:separate user profile)
#we can maintain separate cookies, can maintain separate local storage,can create multiple indipentant pages


#Pages -page Represents an individual browser tab
#can navigate to URL's, can locate web elements, can take screenshots,handle alerts, popups, etc..
#incase of an automation script:
#by default the browser will be chromium, browser channel will be chrome, context and pages will new.
#PAGE - is the built-in class of syc playwright which is capable to open new browser,page for each test case and close all of these once test is finish
#page(standard variable name) - is the object of PAGE Class,which is a fixture.

from playwright.sync_api import sync_playwright
class TestBrowserContest:
    def test_browser_context(self):
        with sync_playwright() as p:  #p is a variable
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            context2 = browser.new_context()
            page = context.new_page()
            page.goto("https://groceryapp.uniqassosiates.com/admin/login")
            page.wait_for_timeout(3000)
            page.close()
            context.close()
            page2 = context2.new_page()
            page2.goto("https://en.wikipedia.org/wiki/India")
            page2.wait_for_timeout(3000)
            page2.close()
            context2.close()
            browser.close()

