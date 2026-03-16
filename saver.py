import time
import typing
import webbrowser


class Saver:
    def open_in_browser(self, links: typing.Dict, delay=1):
        """
        Открывает каждый линк из links в новой вкладке дефолтного браузера
        :param links:
        :param delay:
        :return:
        """
        for url in links.values():
            webbrowser.open_new_tab(url)
            time.sleep(delay)