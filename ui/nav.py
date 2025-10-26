from PyQt5.QtWidgets import QToolBar, QAction, QLineEdit
from PyQt5.QtCore import QUrl

def create_nav_bar(window, tabs):
    nav_bar = QToolBar("Navigation")
    window.addToolBar(nav_bar)

    # Back, Forward, Home
    nav_bar.addAction(QAction("←", window, triggered=lambda: tabs.currentWidget().back()))
    nav_bar.addAction(QAction("→", window, triggered=lambda: tabs.currentWidget().forward()))
    nav_bar.addAction(QAction("🏠", window, triggered=lambda: tabs.currentWidget().setUrl(QUrl("https://www.yahoo.com"))))

    # Address bar
    address_bar = QLineEdit()
    address_bar.setPlaceholderText("Enter URL")
    address_bar.returnPressed.connect(lambda: tabs.currentWidget().setUrl(QUrl(address_bar.text())))
    nav_bar.addWidget(address_bar)

    # Search bar
    search_bar = QLineEdit()
    search_bar.setPlaceholderText("Search...")
    search_bar.returnPressed.connect(lambda: tabs.currentWidget().setUrl(QUrl(f"https://www.google.com/search?q={search_bar.text()}")))
    nav_bar.addWidget(search_bar)

    # Download icon (placeholder)
    nav_bar.addAction(QAction("⬇️", window))

    # Settings icon
    nav_bar.addAction(QAction("⚙️", window, triggered=lambda: tabs.currentWidget().setUrl(QUrl("browser://settings"))))