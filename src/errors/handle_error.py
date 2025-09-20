from src.errors.errors_types.http_not_found import HttpNotFoundError
from src.errors.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError
from src.errors.errors_types.http_bad_request import HttpBadRequestError

from src.http_types.http_response import HttpResponse

def handle_error(error: Exception) -> HttpResponse:
    if isinstance(error, (HttpNotFoundError, HttpUnprocessableEntityError, HttpBadRequestError)):
        return HttpResponse(
            status_code=error.status_code,
            body={
                "error": {
                    "name": error.name,
                    "message": error.message
                }
            }
        )
    return HttpResponse(
        status_code=500,
        body={
            "error":{
                "name": "Server Error",
                "message": str(error)
            }
        }
    )
