from .address_model import Addresses
from .contact_model import Contact
from .emergency_contact_model import EmergencyContact
from .identification_model import IdentificationDocument
from .person_category_model import PersonCategory
from .person_model import Person
from .preferences_model import Preference
from .social_profiles_model import SocialProfile


'''
person_service/
│
├── models.py
├── serializers.py
├── views.py
├── urls.py
├── services/
│   ├── person_service.py
│   ├── address_service.py
│   └── contact_service.py
│
└── repositories/
    ├── person_repository.py
    └── contact_repository.py

'''