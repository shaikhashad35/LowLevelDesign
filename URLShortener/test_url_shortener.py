from .url_shortener import URLShortener

class UnitTestURLShortener():
    def __init__(self):
        self.url_shortener = URLShortener()

    def test_shorten_and_retrieve(self):
        long_url = "https://www.example.com/some/very/long/url"
        short_url = self.url_shortener.shorten_url(long_url)
        assert short_url is not None, "Short URL should not be None"
        
        retrieved_long_url = self.url_shortener.retrieve_long_url(short_url)
        assert retrieved_long_url == long_url, "Retrieved long URL should match the original"

    
if __name__ == "__main__":
    test_suite = UnitTestURLShortener()
    test_suite.test_shorten_and_retrieve()
    print("All tests passed!")