from flask import Request
import urllib.parse


def _json_strings(data, key):
    if isinstance(data, str):
        yield key, data
    elif isinstance(data, dict):
        for name, value in data.items():
            yield key, str(name)
            yield from _json_strings(value, str(name))
    elif isinstance(data, list):
        for value in data:
            yield from _json_strings(value, key)

class RequestContext:
    def __init__(self, request: Request):
        self._ip_address = request.remote_addr
        self._method = request.method
        self._path = request.path
        self._inputs = {}

        # Check every value: a repeated parameter must not hide behind the first one.
        values = []
        for source in (request.args, request.form):
            for key in source:
                values.extend((key, value) for value in source.getlist(key))
        values.extend(_json_strings(request.get_json(silent=True), 'json'))

        for index, (key, value) in enumerate(values):
            self._inputs[f"{key}[{index}]"] = urllib.parse.unquote(value)
    
    @property
    def ip_address(self) -> str:
        return self._ip_address

    @property
    def method(self) -> str:
        return self._method
    
    @property
    def path(self) -> str:
        return self._path
    
    @property
    def inputs(self) -> dict:
        return self._inputs
    
    