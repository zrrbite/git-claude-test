import json
import os
import string

BASE62_CHARS = string.digits + string.ascii_lowercase + string.ascii_uppercase
DEFAULT_STORAGE = "urls.json"


class URLShortener:
    def __init__(self, storage_path=DEFAULT_STORAGE):
        self.storage_path = storage_path
        self._data = self._load()

    def _load(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, "r") as f:
                return json.load(f)
        return {"counter": 0, "urls": {}}

    def _save(self):
        with open(self.storage_path, "w") as f:
            json.dump(self._data, f, indent=2)

    def _encode(self, num):
        if num == 0:
            return BASE62_CHARS[0]
        result = []
        while num > 0:
            result.append(BASE62_CHARS[num % 62])
            num //= 62
        return "".join(reversed(result))

    def shorten(self, url):
        # Check if URL already shortened
        for code, stored_url in self._data["urls"].items():
            if stored_url == url:
                return code

        self._data["counter"] += 1
        code = self._encode(self._data["counter"])
        self._data["urls"][code] = url
        self._save()
        return code

    def resolve(self, code):
        return self._data["urls"].get(code)

    def list_urls(self):
        return dict(self._data["urls"])

    def delete(self, code):
        if code in self._data["urls"]:
            del self._data["urls"][code]
            self._save()
            return True
        return False
