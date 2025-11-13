# test_books_tls.py
import requests
from requests.adapters import HTTPAdapter
import ssl

class TLSAdapter(HTTPAdapter):
    def __init__(self, ssl_context=None, **kwargs):
        self.ssl_context = ssl_context
        super().__init__(**kwargs)
    def init_poolmanager(self, *args, **kwargs):
        kwargs['ssl_context'] = self.ssl_context
        return super().init_poolmanager(*args, **kwargs)

def test_get_books_via_openssl():
    context = ssl.create_default_context()
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.maximum_version = ssl.TLSVersion.TLSv1_3

    s = requests.Session()
    s.mount("https://", TLSAdapter(context))

    url = "https://simple-books-api.click/books"
    resp = s.get(url, timeout=10)
    assert resp.status_code == 200
    assert resp.headers.get("content-type", "").startswith("application/json")
