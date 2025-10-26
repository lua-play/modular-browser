from PyQt5.QtWidgets import QTabWidget
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl

class TabManager(QTabWidget):
    def __init__(self):
        super().__init__()
        self.setTabsClosable(True)
        self.tabCloseRequested.connect(self.removeTab)
        self.new_tab()

    def new_tab(self):
        browser = QWebEngineView()
        browser.setUrl(QUrl("https://www.yahoo.com"))
        self.addTab(browser, "New Tab")
        self.setCurrentWidget(browser)