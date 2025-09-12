# TODO:
# Build a tiny CLI:
# Usage:
#   python q12_cli_http_client.py GET https://jsonplaceholder.typicode.com/posts/1
#   python q12_cli_http_client.py POST https://jsonplaceholder.typicode.com/posts '{"title":"x","body":"y","userId":1}'
# Requirements:
# - Accept method in {GET, POST, PUT, DELETE}
# - Optional JSON body for POST/PUT (as a raw JSON string argument)
# - Print status code and JSON (if any) or text.
# - Handle invalid method and JSON errors gracefully.

import sys
import json
import requests

def main(argv):
    # your code here
    pass

if __name__ == "__main__":
    main(sys.argv[1:])
