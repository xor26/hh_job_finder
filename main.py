import threading
import httpx
from lxml import html

from checker import Checker
from conf import vacancy_search_query
from saver import Saver


def get_links(page_url, links):
    r = httpx.get(page_url)
    tree = html.fromstring(r.text)
    vacs_html = tree.xpath("//div[contains(@class, 'vacancy-info')]")
    for v in vacs_html:
        title = v.xpath("string(.//a[@data-qa='serp-item__title'])")
        link = v.xpath('.//a[@data-qa="serp-item__title"]/@href')[0]
        link = link.split("?")[0]
        links[title] = link


urls = []
for page in range(6):
    url = f"https://spb.hh.ru/search/vacancy?text={vacancy_search_query}&area=2&page={page}"
    urls.append(url)

links = {}
threads = []
for link in urls:
    t = threading.Thread(target=get_links, args=(link, links))
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()

ch = Checker()
links = {k: v for k, v in links.items() if ch.is_python_related(k)}
Saver().open_in_browser(links)
