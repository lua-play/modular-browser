# plain_browser.py
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl
import sys

def main():
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("Plain Jane Browser")

    browser = QWebEngineView()
    browser.setUrl(QUrl("https://www.yahoo.com"))

    window.setCentralWidget(browser)
    window.resize(800, 600)
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()