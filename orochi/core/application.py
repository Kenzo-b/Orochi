from orochi.http.request import Request
from orochi.http.HttpResponse import HttpResponse


class Application:

    def __init__(self, config):
        self._config = config
        self._routes = {}

    async def __call__(self, scope, receive, send):

        match scope['type']:
            case 'websocket':
                pass

            case 'lifespan':
                pass

            case 'http':

                request: Request = Request(scope, receive)
                handler = self.routes.get(request.path)

                if handler:
                    response = await handler(request)
                else:
                    response = HttpResponse(404, None, 'Not Found')
                await response.send(send)

    def register_controller(self, controllers):
        if isinstance(controllers, list):
            for controller in controllers:
                for key, value in controller.__orochi_routes__.items():
                    self.routes[key] = value[0]
        else:
            for key, value in controllers.__orochi_routes__.items():
                self.routes[key] = value[0]