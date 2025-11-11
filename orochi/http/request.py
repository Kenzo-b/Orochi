from urllib.parse import parse_qs

class Request:

    def __init__(self, scope, receive):
        self._scope = scope
        self._receive = receive
        self._method: str = scope['method']
        self._path: str = scope['path']
        self._headers: dict = scope['headers']
        self._query_params = parse_qs(scope.get("query_string", b"").decode())
        self._body = None

    @property
    def method(self):
        return self._method

    @property
    def path(self):
        return self._path

    @property
    def headers(self):
        return self._headers

    @property
    def query_params(self):
        return self._query_params

    async def body(self):
        if not self._body:
            self._body = (await self._receive()).get('body', b"").decode()
        return self._body