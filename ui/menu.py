from PyQt5.QtWidgets import QMenuBar, QMenu, QAction, QDialog, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import QUrl

def create_menu_bar(window, tabs):
    menu_bar = window.menuBar()

    # File
    file_menu = QMenu("File", window)
    file_menu.addAction(QAction("New Tab", window, triggered=lambda: tabs.new_tab()))
    file_menu.addAction(QAction("Exit", window, triggered=window.close))

    # View
    view_menu = QMenu("View", window)
    view_menu.addAction(QAction("Reload", window, triggered=lambda: tabs.currentWidget().reload()))

    # Help
    help_menu = QMenu("Help", window)
    # Open an internal About dialog instead of navigating the active tab to an
    # external URL. Previously this navigated to a placeholder domain which
    # may be redirecting to unwanted sites.
    help_menu.addAction(QAction("About", window, triggered=lambda: show_about_dialog(window)))

    # Settings
    settings_menu = QMenu("⚙️ Settings", window)
    settings_menu.addAction(QAction("Browser Settings", window, triggered=lambda: show_settings_dialog(window)))

    # Add to menu bar
    menu_bar.addMenu(file_menu)
    menu_bar.addMenu(view_menu)
    menu_bar.addMenu(help_menu)
    menu_bar.addMenu(settings_menu)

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

def show_about_dialog(parent):
    dialog = QDialog(parent)
    dialog.setWindowTitle("About This Browser")

    layout = QVBoxLayout()
    layout.addWidget(QLabel("<h2>Modular Python Browser</h2>"))
    layout.addWidget(QLabel("Version 1.0"))
    layout.addWidget(QLabel("Built with PyQt5 and PyQtWebEngine"))
    layout.addWidget(QLabel("Created by Matthew"))

    close_btn = QPushButton("Close")
    close_btn.clicked.connect(dialog.close)
    layout.addWidget(close_btn)

    dialog.setLayout(layout)
    dialog.exec_()