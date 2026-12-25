"""Insert data into products table

Revision ID: 1a2b3c4d5e05
Revises: 1a2b3c4d5e04
Create Date: 2025-11-08 11:52:06.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column


# revision identifiers, used by Alembic.
revision = '1a2b3c4d5e05'
down_revision = '1a2b3c4d5e04'
branch_labels = None
depends_on = None


def upgrade():
    categories_table = table(
        'categories',
        column('id', sa.Integer),
        column('name', sa.String),
    )
    products_table = table(
        'products',
        column('name', sa.String),
        column('price', sa.Float),
        column('active', sa.Boolean),
        column('category_id', sa.Integer),
    )

    op.bulk_insert(categories_table, [
        {'name': 'Electronics'},
        {'name': 'Books'},
        {'name': 'Clothing'},
        {'name': 'Home'},
    ])

    op.bulk_insert(products_table, [
        {'name': 'Laptop', 'price': 1200.0, 'active': True, 'category_id': 1},
        {'name': 'Smartphone', 'price': 800.0, 'active': True, 'category_id': 1},
        {'name': 'Novel', 'price': 20.0, 'active': True, 'category_id': 2},
        {'name': 'T-Shirt', 'price': 25.0, 'active': False, 'category_id': 3},
        {'name': 'Headphones', 'price': 60.0, 'active': True, 'category_id': 1},
        {'name': 'Dictionary', 'price': 35.0, 'active': True, 'category_id': 2},
        {'name': 'Jeans', 'price': 45.0, 'active': True, 'category_id': 3},
        {'name': 'Lamp', 'price': 30.0, 'active': True, 'category_id': 4},
    ])


def downgrade():
    op.execute("""
        DELETE FROM products
        WHERE name IN ('Laptop', 'Smartphone', 'Novel', 'T-Shirt', 'Headphones', 'Dictionary', 'Jeans', 'Lamp');
    """)
    op.execute("""
        DELETE FROM categories
        WHERE name IN ('Electronics', 'Books', 'Clothing', 'Home');
    """)
