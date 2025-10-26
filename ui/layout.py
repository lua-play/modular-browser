from PyQt5.QtWidgets import (
    QMainWindow, QToolBar, QAction, QLineEdit, QMenuBar, QMenu, QDialog,
    QVBoxLayout, QLabel, QPushButton
)
from PyQt5.QtCore import QUrl
from core.tabs import TabManager
from core.bookmarks import add_bookmark, get_bookmark_list

def create_main_window():
    window = QMainWindow()
    window.setWindowTitle("Modular Python Browser")
    window.resize(800, 600)

    tabs = TabManager()
    window.setCentralWidget(tabs)

    # 🧭 Menu Bar
    menu_bar = window.menuBar()

    file_menu = QMenu("File", window)
    file_menu.addAction(QAction("New Tab", window, triggered=lambda: tabs.new_tab()))
    file_menu.addAction(QAction("Exit", window, triggered=window.close))

    view_menu = QMenu("View", window)
    view_menu.addAction(QAction("Reload", window, triggered=lambda: tabs.currentWidget().reload()))

    help_menu = QMenu("Help", window)
    help_menu.addAction(QAction("About", window, triggered=lambda: tabs.currentWidget().setUrl(QUrl("https://yourdomain.com/about"))))

    settings_menu = QMenu("⚙️ Settings", window)
    settings_menu.addAction(QAction("Browser Settings", window, triggered=lambda: show_settings_dialog(window)))

    menu_bar.addMenu(file_menu)
    menu_bar.addMenu(view_menu)
    menu_bar.addMenu(help_menu)
    menu_bar.addMenu(settings_menu)

    # 🧰 Navigation Toolbar
    nav_bar = QToolBar("Navigation")
    window.addToolBar(nav_bar)

    nav_bar.addAction(QAction("←", window, triggered=lambda: tabs.currentWidget().back()))
    nav_bar.addAction(QAction("→", window, triggered=lambda: tabs.currentWidget().forward()))
    nav_bar.addAction(QAction("🏠", window, triggered=lambda: tabs.currentWidget().setUrl(QUrl("https://www.yahoo.com"))))

    address_bar = QLineEdit()
    address_bar.setPlaceholderText("Enter URL")
    address_bar.returnPressed.connect(lambda: tabs.currentWidget().setUrl(QUrl(address_bar.text())))
    nav_bar.addWidget(address_bar)

    search_bar = QLineEdit()
    search_bar.setPlaceholderText("Search...")
    search_bar.returnPressed.connect(lambda: tabs.currentWidget().setUrl(QUrl(f"https://www.google.com/search?q={search_bar.text()}")))
    nav_bar.addWidget(search_bar)

    nav_bar.addAction(QAction("⬇️", window))  # Download icon (placeholder)
    nav_bar.addAction(QAction("⚙️", window, triggered=lambda: tabs.currentWidget().setUrl(QUrl("browser://settings"))))

    return window

# ⚙️ Settings Dialog
def show_settings_dialog(parent):
    dialog = QDialog(parent)
    dialog.setWindowTitle("Browser Settings")
    layout = QVBoxLayout()
    layout.addWidget(QLabel("Settings page placeholder."))
    close_btn = QPushButton("Close")
    close_btn.clicked.connect(dialog.close)
    layout.addWidget(close_btn)
    dialog.setLayout(layout)
    dialog.exec_()