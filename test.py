# from pprint import pprint
# #
import requests
def test_get_books():
    url = "http://simple-books-api.click/books"
    response = requests.get(
        url = url
    )
    print(response)
    print(response.status_code)
    print(response.text)
    print(response.url)

# import requests
#
# def test_https():
#     url = "https://simple-books-api.click/books"
#     try:
#         response = requests.get(url, timeout=10)
#         print("Status code:", response.status_code)
#         print("Response JSON:", response.json())
#     except requests.exceptions.SSLError as ssl_err:
#         print("SSL error:", ssl_err)
#     except requests.exceptions.RequestException as req_err:
#         print("Request error:", req_err)
#     except Exception as e:
#         print("Other error:", e)
#
# test_https()
# import ssl, socket
#
# hostname = "simple-books-api.click"
# context = ssl.create_default_context()
#
# with socket.create_connection((hostname, 443)) as sock:
#     with context.wrap_socket(sock, server_hostname=hostname) as ssock:
#         print(ssock.version())
#
# import ssl
# print("OpenSSL version:", ssl.OPENSSL_VERSION)