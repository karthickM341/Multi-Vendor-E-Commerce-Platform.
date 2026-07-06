from sqlalchemy.orm import Session

from app.models.category import Category


class CategoryService:
    """
    Business logic for Category Management
    """

    # ==========================================================
    # Create Category
    # ==========================================================

    @staticmethod
    def create_category(
        db: Session,
        name: str,
        description: str = None,
    ):
        """
        Create a new category.
        """

        existing = (
            db.query(Category)
            .filter(Category.name == name)
            .first()
        )

        if existing:
            raise ValueError("Category already exists.")

        category = Category(
            name=name,
            description=description,
        )

        db.add(category)
        db.commit()
        db.refresh(category)

        return category

    # ==========================================================
    # Get All Categories
    # ==========================================================

    @staticmethod
    def get_all_categories(
        db: Session,
    ):
        """
        Return all categories.
        """

        return (
            db.query(Category)
            .order_by(Category.name)
            .all()
        )

    # ==========================================================
    # Get Category By ID
    # ==========================================================

    @staticmethod
    def get_category(
        db: Session,
        category_id: int,
    ):
        """
        Return category by ID.
        """

        category = (
            db.query(Category)
            .filter(Category.id == category_id)
            .first()
        )

        if not category:
            raise ValueError("Category not found.")

        return category

    # ==========================================================
    # Update Category
    # ==========================================================

    @staticmethod
    def update_category(
        db: Session,
        category_id: int,
        name: str = None,
        description: str = None,
        is_active: bool = None,
    ):
        """
        Update category.
        """

        category = CategoryService.get_category(
            db,
            category_id,
        )

        if name is not None:
            category.name = name

        if description is not None:
            category.description = description

        if is_active is not None:
            category.is_active = is_active

        db.commit()
        db.refresh(category)

        return category

    # ==========================================================
    # Delete Category
    # ==========================================================

    @staticmethod
    def delete_category(
        db: Session,
        category_id: int,
    ):
        """
        Delete category.
        """

        category = CategoryService.get_category(
            db,
            category_id,
        )

        db.delete(category)
        db.commit()

        return {
            "message": "Category deleted successfully."
        }

    # ==========================================================
    # Activate Category
    # ==========================================================

    @staticmethod
    def activate_category(
        db: Session,
        category_id: int,
    ):
        """
        Activate category.
        """

        category = CategoryService.get_category(
            db,
            category_id,
        )

        category.is_active = True

        db.commit()
        db.refresh(category)

        return category

    # ==========================================================
    # Deactivate Category
    # ==========================================================

    @staticmethod
    def deactivate_category(
        db: Session,
        category_id: int,
    ):
        """
        Deactivate category.
        """

        category = CategoryService.get_category(
            db,
            category_id,
        )

        category.is_active = False

        db.commit()
        db.refresh(category)

        return category

    # ==========================================================
    # Search Categories
    # ==========================================================

    @staticmethod
    def search_categories(
        db: Session,
        keyword: str,
    ):
        """
        Search categories by name.
        """

        return (
            db.query(Category)
            .filter(
                Category.name.ilike(f"%{keyword}%")
            )
            .all()
        )