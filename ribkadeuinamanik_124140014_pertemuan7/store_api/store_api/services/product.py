from ..models.product import Product


class ProductService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Product).filter(Product.is_active == True).all()

    @staticmethod
    def get_by_id(dbsession, product_id: int):
        return dbsession.get(Product, product_id)

    @staticmethod
    def get_by_sku(dbsession, sku: str):
        return dbsession.query(Product).filter(Product.sku == sku).first()

    @staticmethod
    def create(dbsession, data: dict):
        product = Product(**data)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def update(dbsession, product: Product, data: dict):
        for field, value in data.items():
            setattr(product, field, value)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def delete(dbsession, product: Product):
        product.is_active = False
        dbsession.add(product)
        dbsession.flush()