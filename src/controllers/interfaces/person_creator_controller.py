from typing import Dict
from abc import ABC, abstractmethod


class PersonCreatorControllerInterface(ABC):

    @abstractmethod
    def person_create(self, person_data: Dict) -> Dict:
        pass
