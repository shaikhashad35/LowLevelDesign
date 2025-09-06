
from abc import ABC, abstractmethod
import threading 
import itertools

class URLShorteningStrategy(ABC):
    @abstractmethod
    def generate_short_url(self, long_url):
        pass

class Base62URLShorteningStrategy(URLShorteningStrategy):
    
    def __init__(self):
        self.counter = itertools.count(1)
        self.lock = threading.Lock()
    
    def generate_short_url(self, long_url):
        with self.lock:
            id = next(self.counter)
            return self._encode_base62(id)
        
    def _encode_base62(self, num):
        characters = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        base = len(characters)
        encoded = []

        while num > 0:
            num, rem = divmod(num, base)
            encoded.append(characters[rem])

        return ''.join(reversed(encoded))
    
class URLShortener:
    def __init__(self, strategy=None):
        self.url_map = {}
        self.strategy = strategy if strategy else Base62URLShorteningStrategy()
        self.lock = threading.Lock()
        self.short_to_long = {}
    
    def shorten_url(self, long_url):
        with self.lock:
            if long_url in self.url_map:
                return self.url_map[long_url]
            short_url = self.strategy.generate_short_url(long_url)
            self.url_map[long_url] = short_url
            self.short_to_long [short_url] = long_url
            return short_url
    
    def retrieve_long_url(self, short_url):
        with self.lock:
            return self.short_to_long.get(short_url, None)