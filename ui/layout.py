from PyQt5.QtWidgets import QMainWindow
from core.tabs import TabManager
from ui.menu import create_menu_bar
from ui.nav import create_nav_bar
from ui.toolbar import create_toolbar

def create_main_window():
    window = QMainWindow()
    window.setWindowTitle("Modular Python Browser")
    window.resize(800, 600)

    tabs = TabManager()
    window.setCentralWidget(tabs)

    # Modular UI setup
    create_menu_bar(window, tabs)
    create_nav_bar(window, tabs)
    create_toolbar(window, tabs)

    return window