from math import ceil


def paginate(query, page: int = 1, page_size: int = 10):
    """
    Generic pagination helper.

    Args:
        query: SQLAlchemy query object
        page: Current page number
        page_size: Number of records per page

    Returns:
        Dictionary containing paginated data.
    """

    if page < 1:
        page = 1

    if page_size < 1:
        page_size = 10

    total = query.count()

    items = (
        query
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "page": page,
        "page_size": page_size,
        "total_records": total,
        "total_pages": ceil(total / page_size) if total else 0,
        "items": items,
    }