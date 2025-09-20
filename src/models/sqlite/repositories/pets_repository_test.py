from unittest import mock
from src.models.sqlite.entities.pets import PetsTable
from .pets_repository import PetsRepository
from mock_alchemy.mocking import UnifiedAlchemyMagicMock
from sqlalchemy.orm.exc import NoResultFound

class MockConnection:
    def __init__(self):
        self.session = UnifiedAlchemyMagicMock(
            data =[
                (
                    [mock.call.query(PetsTable)],
                    [PetsTable(name="burro", type="cachorro"), 
                    PetsTable(name="gato", type="cat")],
                )
            ]
        )
    
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

class MockConnectionNoResult:
    def __init__(self):
        self.session = UnifiedAlchemyMagicMock()
        self.session.query.side_effect = self.__raise_no_result_found

    def __raise_no_result_found(self, *args, **kwargs):
        raise NoResultFound("NoResultFound")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

def test_list_pets():
    mock_connection = MockConnection()
    repo = PetsRepository(mock_connection)
    response = repo.list_pets()
    assert response[0].name == "burro"

def test_delete_pet():
    mock_connection = MockConnection()
    repo = PetsRepository(mock_connection)
    repo.delete_pets("burro")
    mock_connection.session.query.assert_called_once_with(PetsTable)
    mock_connection.session.all.assert_not_called()
    mock_connection.session.delete.assert_called_once()

def test_list_pets_no_result():
    mock_connection = MockConnectionNoResult()
    repo = PetsRepository(mock_connection)

    mock_connection.session.query.assert_not_called()
