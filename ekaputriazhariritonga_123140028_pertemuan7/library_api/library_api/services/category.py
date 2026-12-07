from typing import List, Optional
from ..models.category import Category


class CategoryService:
    @staticmethod
    def get_all(dbsession) -> List[Category]:
        return dbsession.query(Category).filter(Category.is_active == True).all()

    @staticmethod
    def get_by_id(dbsession, category_id: int) -> Optional[Category]:
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_by_name(dbsession, name: str) -> Optional[Category]:
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def create(dbsession, data: dict) -> Category:
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update(dbsession, category: Category, update_data: dict) -> Category:
        for field, value in update_data.items():
            setattr(category, field, value)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def delete(dbsession, category: Category) -> None:
        category.is_active = False
        dbsession.add(category)
        dbsession.flush()
