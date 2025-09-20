from src.models.sqlite.interfaces.people_repository import PeopleRepositoryInterface
from src.models.sqlite.entities.people import PeopleTable
from src.controllers.interfaces.person_finder_controller import PersonFinderControllerInterface
from src.errors.errors_types.http_not_found import HttpNotFoundError
from typing import Dict


class PersonFinderController(PersonFinderControllerInterface):
    def __init__(self, person_repository: PeopleRepositoryInterface):
        self.__person_repository = person_repository

    def find_person(self, person_id: int):
        person = self.__find_person_in_database(person_id)
        response = self.__format_response(person)
        return response

    def __find_person_in_database(self, person_id: int):
        person = self.__person_repository.get_person(person_id)
        if not person:
            raise HttpNotFoundError("Person not found")
        return person
 
    def __format_response(self, person: PeopleTable) -> Dict:
        return {
            "data":{
                "type": "Person",
                "count": 1,
                "attributes": { 
                    "first_name": person.first_name,
                    "last_name": person.last_name,
                    "pet_name": person.pet_name,

                }
              }
        }
