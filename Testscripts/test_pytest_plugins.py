#Python playwright make use of pytest plugins to establish key features and functionalities.
#  1.HTML report(pytest-html)
#pip install pytest-html
#Run command
# pytest file_name --html=reports/loginreport.html --self-contained-html
#  2.pytest-timeout
#pip pytest-timeout
#  3.pytest-order
#  4.pytest-cov
#Run command
# pytest file_name --cov=Package_name --cov-report=html --cov-report=term-missing
#  the coverage report get generated inside a folder (htmlcov) as index.html
#  5.pytest-xdist
#Run command
#pytest file_name -n auto
#pytest file_name -n number
#parallel testing is the practice of running multipple automated tests simultaneously accross different cpu cores or machines,instead of one after another.
#  6.pyest-rerunfailures
#Run command
#pytest file_name.py --reruns number
#it is used to automatically rerun flaky test cases(inconsistent failes eg:network error)
#the plugin automatically reexecutes a failed test a specify number of times right after it failes.



from playwright.sync_api import Page,expect
from Constants.constants import baseurl
from Constants import constants
from Pages.LoginPage import LoginPage
from Pages.dashboard import Dashboard
from utilities.excel_read import ExcelRead
from utilities.json_readf import data
import pytest
class TestPlugins:
    @pytest.mark.timeout(100)
    @pytest.mark.order(1)
    def test_valid_login(self,page:Page):
        page.goto(constants.baseurl)
        log=LoginPage(page)
        log.enter_username("admin")
        page.wait_for_timeout(3000)
        log.enter_password("admin")
        log.enter_login()
