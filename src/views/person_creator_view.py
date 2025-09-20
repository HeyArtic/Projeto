from src.views.interfaces.view_interface import ViewInterface
from src.http_types.http_request import HttpRequest
from src.http_types.http_response import HttpResponse
from src.controllers.interfaces.person_creator_controller import PersonCreatorControllerInterface

class PersonCreatorView(ViewInterface):

    def __init__(self, controller: PersonCreatorControllerInterface) -> None:
        self.__controller = controller
        
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        person_data = http_request.body
        body_response = self.__controller.person_create(person_data)

        return HttpResponse(status_code=201, body=body_response)
