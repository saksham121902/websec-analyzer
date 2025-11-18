import unittest
from src.websec_analyzer.crawler.crawler import WebCrawler

class TestWebCrawler(unittest.TestCase):

    def setUp(self):
        self.crawler = WebCrawler()

    def test_crawl_single_page(self):
        url = "http://example.com"
        links = self.crawler.crawl(url)
        self.assertIsInstance(links, list)
        self.assertGreater(len(links), 0)

    def test_crawl_invalid_url(self):
        url = "http://invalid-url"
        with self.assertRaises(ValueError):
            self.crawler.crawl(url)

    def test_crawl_with_depth(self):
        url = "http://example.com"
        depth = 2
        links = self.crawler.crawl(url, depth=depth)
        self.assertIsInstance(links, list)
        self.assertGreater(len(links), 0)

    def test_crawl_empty_url(self):
        url = ""
        with self.assertRaises(ValueError):
            self.crawler.crawl(url)

if __name__ == '__main__':
    unittest.main()