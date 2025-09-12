# TODO:
# Implement fetch_data(url: str) that:
# - GETs the URL
# - Prints "Success" if 200
# - Prints "Client Error" if 400–499
# - Prints "Server Error" if 500–599
# - Else prints "Unexpected status code: <code>"
# - Handles exceptions (ConnectionError, Timeout) and prints a message.
# Test with:
#  - https://jsonplaceholder.typicode.com/posts/1  (should be 200)
#  - https://jsonplaceholder.typicode.com/invalid  (404)
#  - an obviously wrong URL like http://does-not-exist.example (should except)

import requests

def fetch_data(url: str) -> None:
    # your code here
    pass

if __name__ == "__main__":
    # tests
    pass
