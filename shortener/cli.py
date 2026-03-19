import argparse

from .core import URLShortener


def main(args=None):
    parser = argparse.ArgumentParser(description="URL Shortener")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # shorten
    sp = subparsers.add_parser("shorten", help="Shorten a URL")
    sp.add_argument("url", help="The URL to shorten")

    # resolve
    sp = subparsers.add_parser("resolve", help="Resolve a short code to its URL")
    sp.add_argument("code", help="The short code to resolve")

    # list
    subparsers.add_parser("list", help="List all shortened URLs")

    # delete
    sp = subparsers.add_parser("delete", help="Delete a shortened URL")
    sp.add_argument("code", help="The short code to delete")

    parsed = parser.parse_args(args)
    shortener = URLShortener()

    if parsed.command == "shorten":
        code = shortener.shorten(parsed.url)
        print(f"Shortened: {parsed.url} -> {code}")

    elif parsed.command == "resolve":
        url = shortener.resolve(parsed.code)
        if url:
            print(f"{parsed.code} -> {url}")
        else:
            print(f"Code '{parsed.code}' not found")

    elif parsed.command == "list":
        urls = shortener.list_urls()
        if urls:
            for code, url in urls.items():
                print(f"  {code} -> {url}")
        else:
            print("No URLs stored")

    elif parsed.command == "delete":
        if shortener.delete(parsed.code):
            print(f"Deleted: {parsed.code}")
        else:
            print(f"Code '{parsed.code}' not found")
