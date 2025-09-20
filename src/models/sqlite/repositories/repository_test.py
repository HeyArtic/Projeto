import pytest
from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pets_repository import PetsRepository
from src.models.sqlite.repositories.people_repository import PeopleRepository

db_connection_handler.connect_to_db()

@pytest.mark.skip(reason="Requires database setup")
def test_list_pets():
    repo = PetsRepository(db_connection_handler)
    repository = repo.list_pets()
    print()
    print(repository)

@pytest.mark.skip(reason="Requires database setup")
def test_delete_pet():
    repo = PetsRepository(db_connection_handler)
    repo.delete_pets("burro")

def test_insert_person():
    first_name = "John"
    last_name = "Doe"
    age = 20
    pet_id = 2

    repo = PeopleRepository(db_connection_handler)
    repo.insert_person(first_name, last_name, age, pet_id)

def test_get_person():
    person_id = 1
    repo = PeopleRepository(db_connection_handler)
    response = repo.get_person(person_id)
    print(response)