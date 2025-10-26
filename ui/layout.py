from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl


def create_main_window(start_url: str = "https://www.google.com") -> QMainWindow:
	"""Create and return the main application window.

	This mirrors the simple browser window used in `plain_browser.py` but
	does not start the QApplication event loop. The caller is responsible
	for creating the QApplication and executing the event loop.

	Args:
		start_url: URL to load in the main web view.

	Returns:
		A configured QMainWindow instance ready to be shown.
	"""
	window = QMainWindow()
	window.setWindowTitle("Modular Browser")

	browser = QWebEngineView()
	browser.setUrl(QUrl(start_url))

	window.setCentralWidget(browser)
	window.resize(768, 768)     # 👈 Set size here



	return window
