import re
from typing import Dict
from src.models.sqlite.interfaces.people_repository import PeopleRepositoryInterface
from src.controllers.interfaces.person_creator_controller import PersonCreatorControllerInterface
from src.errors.errors_types.http_bad_request import HttpBadRequestError

class PersonCreatorController(PersonCreatorControllerInterface):
    def __init__(self, person_repository: PeopleRepositoryInterface):
        self.__person_repository = person_repository

    def person_create(self, person_data: Dict) -> Dict:
        first_name = person_data["first_name"]
        last_name = person_data["last_name"]
        age = person_data["age"]
        pet_id = person_data["pet_id"]

        self.__validate_first_and_last_name(first_name, last_name)
        self.__validate_age_minimum(age)
        self.__insert_person_in_database(first_name, last_name, age, pet_id)
        response = self.__format_response(person_data)
        return response

    def __validate_first_and_last_name(self, first_name: str, last_name:  str) -> None:
        non_valid_characters = re.compile(r'[^a-zA-Z]')

        if non_valid_characters.search(first_name) or non_valid_characters.search(last_name):
            raise HttpBadRequestError("Invalid characters in name")

    def __validate_age_minimum(self, age: int) -> None:
        if age < 18:
            raise HttpBadRequestError("Age must be at least 18")

    def __insert_person_in_database(self, first_name: str, last_name: str, age: int, pet_id: int) -> None:
        self.__person_repository.insert_person(first_name, last_name, age, pet_id)

    def __format_response(self, person_data: Dict) -> Dict:
        return {
            "data": {
                "type": "Person",
                "count": 1,
                "attributes": person_data
            }
        }
