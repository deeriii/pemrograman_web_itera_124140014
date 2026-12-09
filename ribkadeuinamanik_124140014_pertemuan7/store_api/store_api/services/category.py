from ..models.category import Category


class CategoryService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Category).filter(Category.is_active == True).all()

    @staticmethod
    def get_by_id(dbsession, category_id: int):
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_by_name(dbsession, name: str):
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def create(dbsession, data: dict):
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update(dbsession, category: Category, data: dict):
        for field, value in data.items():
            setattr(category, field, value)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def delete(dbsession, category: Category):
        category.is_active = False
        dbsession.add(category)
        dbsession.flush()