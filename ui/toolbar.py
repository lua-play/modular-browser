from PyQt5.QtWidgets import QToolBar, QAction
from PyQt5.QtCore import QUrl
from core.bookmarks import add_bookmark, get_bookmark_list
from PyQt5.QtWidgets import QMenu

def create_toolbar(window, tabs):
    toolbar = QToolBar("Toolbar")
    window.addToolBar(toolbar)

    # Bookmark current page
    bookmark_action = QAction("⭐ Bookmark", window)
    bookmark_action.triggered.connect(lambda: add_bookmark(
        tabs.currentWidget().title(),
        tabs.currentWidget().url().toString()
    ))
    toolbar.addAction(bookmark_action)

    # Bookmark dropdown
    bookmark_menu = QMenu("📚 Bookmarks", window)
    for title, url in get_bookmark_list():
        action = QAction(title, window)
        action.triggered.connect(lambda checked, u=url: tabs.currentWidget().setUrl(QUrl(u)))
        bookmark_menu.addAction(action)

    toolbar.addAction(bookmark_menu.menuAction())