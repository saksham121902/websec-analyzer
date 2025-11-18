class WebCrawler:
    def __init__(self, base_url):
        self.base_url = base_url
        self.visited_links = set()

    def crawl(self, url):
        if url not in self.visited_links:
            self.visited_links.add(url)
            print(f"Crawling: {url}")
            # Here you would implement the logic to fetch the page and extract links
            # For example, using requests and BeautifulSoup
            # response = requests.get(url)
            # soup = BeautifulSoup(response.text, 'html.parser')
            # for link in soup.find_all('a', href=True):
            #     self.crawl(link['href'])

    def start_crawling(self):
        self.crawl(self.base_url)