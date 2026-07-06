from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.permissions import admin_required

from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
    MessageResponse,
)

from app.services.category_service import CategoryService


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


# ------------------------------------------------------------------
# Create Category
# ------------------------------------------------------------------

@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category(
    category: CategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Create a new category.
    Only Admin can create categories.
    """

    admin_required(current_user)

    return CategoryService.create_category(db, category)


# ------------------------------------------------------------------
# Get All Categories
# ------------------------------------------------------------------

@router.get(
    "/",
    response_model=list[CategoryResponse]
)
def get_categories(
    db: Session = Depends(get_db),
):
    """
    Get all product categories.
    """

    return CategoryService.get_all_categories(db)


# ------------------------------------------------------------------
# Get Category By ID
# ------------------------------------------------------------------

@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
def get_category(
    category_id: int,
    db: Session = Depends(get_db),
):
    """
    Get category by ID.
    """

    category = CategoryService.get_category_by_id(
        db,
        category_id
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found."
        )

    return category


# ------------------------------------------------------------------
# Update Category
# ------------------------------------------------------------------

@router.put(
    "/{category_id}",
    response_model=CategoryResponse
)
def update_category(
    category_id: int,
    category: CategoryUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Update category.
    Only Admin can update categories.
    """

    admin_required(current_user)

    updated = CategoryService.update_category(
        db=db,
        category_id=category_id,
        category=category,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found."
        )

    return updated


# ------------------------------------------------------------------
# Delete Category
# ------------------------------------------------------------------

@router.delete(
    "/{category_id}",
    response_model=MessageResponse
)
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Delete category.
    Only Admin can delete categories.
    """

    admin_required(current_user)

    deleted = CategoryService.delete_category(
        db,
        category_id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found."
        )

    return MessageResponse(
        message="Category deleted successfully."
    )