# core/bookmarks.py
bookmarks = []

def add_bookmark(title, url):
    bookmarks.append((title, url))

def get_bookmark_list():
    return bookmarks