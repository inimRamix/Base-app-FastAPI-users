from fastapi_users.db import (
    SQLAlchemyBaseUserTable,
    SQLAlchemyUserDatabase,
)

from .base import Base
from .mixins.id_int_pk import IdIntPk


class User(Base, IdIntPk, SQLAlchemyBaseUserTable[int]):
    pass
