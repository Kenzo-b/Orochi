from orochi.typing.sendable import Sendable

class HttpResponse(Sendable):

    def __init__(self, status=200, headers: dict = None, body=None):
        self.status = status
        self.headers = headers or [("content-type", "text/plain")]
        self.body = body.encode("utf-8") if body else b""

    async def send(self, send):
        await send({
            "type": "http.response.start",
            "status": self.status,
            "headers": [(key.encode(), value.encode()) for key, value in self.headers],
        })
        await send({
            "type": "http.response.body",
            "body": self.body,
        })