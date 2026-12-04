"""A small desktop browser built with PyQt5 and QtWebEngine."""

from __future__ import annotations

import sys

from PyQt5.QtCore import QUrl
from PyQt5.QtWidgets import QAction, QApplication, QLineEdit, QMainWindow, QStatusBar, QToolBar
from PyQt5.QtWebEngineWidgets import QWebEngineView

from url_utils import normalize_url


BOOKMARKS = {
    "PythonGeeks": "https://pythongeeks.org",
    "Facebook": "https://www.facebook.com",
    "LinkedIn": "https://www.linkedin.com",
    "Instagram": "https://www.instagram.com",
    "Twitter": "https://www.twitter.com",
    "Google": "https://www.google.com",
}


class BrowserWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Tiny Desktop Browser")
        self.resize(1200, 800)

        self.browser = QWebEngineView()
        self.browser.urlChanged.connect(self.update_address_bar)
        self.setCentralWidget(self.browser)
        self.setStatusBar(QStatusBar())

        navigation = QToolBar("Navigation")
        self.addToolBar(navigation)
        self._add_action(navigation, "Back", "Go to the previous page.", self.browser.back)
        self._add_action(navigation, "Forward", "Go to the next page.", self.browser.forward)
        self._add_action(navigation, "Refresh", "Reload the current page.", self.browser.reload)
        self._add_action(navigation, "Home", "Open the home page.", self.go_home)
        navigation.addSeparator()
        self.address_bar = QLineEdit()
        self.address_bar.setPlaceholderText("Enter a web address")
        self.address_bar.returnPressed.connect(self.go_from_address_bar)
        navigation.addWidget(self.address_bar)

        bookmarks = QToolBar("Bookmarks")
        self.addToolBar(bookmarks)
        for label, address in BOOKMARKS.items():
            self._add_action(
                bookmarks,
                label,
                f"Open {label}.",
                lambda checked=False, address=address: self.go_to_url(address),
            )

        self.go_home()

    @staticmethod
    def _add_action(toolbar: QToolBar, label: str, status_tip: str, callback) -> None:
        action = QAction(label, toolbar)
        action.setStatusTip(status_tip)
        action.triggered.connect(callback)
        toolbar.addAction(action)

    def go_home(self) -> None:
        self.go_to_url("https://www.google.com")

    def go_from_address_bar(self) -> None:
        try:
            self.go_to_url(self.address_bar.text())
        except ValueError as error:
            self.statusBar().showMessage(str(error), 3000)

    def go_to_url(self, address: str) -> None:
        self.browser.setUrl(QUrl(normalize_url(address)))

    def update_address_bar(self, url: QUrl) -> None:
        self.address_bar.setText(url.toString())
        self.address_bar.setCursorPosition(0)


def main() -> None:
    application = QApplication(sys.argv)
    application.setApplicationName("Tiny Desktop Browser")
    window = BrowserWindow()
    window.show()
    sys.exit(application.exec_())


if __name__ == "__main__":
    main()
