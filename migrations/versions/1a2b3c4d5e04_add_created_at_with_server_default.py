"""Add created_at with server_default

Revision ID: 1a2b3c4d5e04
Revises: 1a2b3c4d5e03
Create Date: 2025-11-07 18:51:55.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '1a2b3c4d5e04'
down_revision = '1a2b3c4d5e03'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('products', schema=None, recreate="always") as batch_op:
        batch_op.add_column(
            sa.Column(
                'created_at',
                sa.DateTime(timezone=True),
                server_default=sa.text('(CURRENT_TIMESTAMP)'),
                nullable=False
            )
        )


def downgrade():
    with op.batch_alter_table('products', schema=None, recreate="always") as batch_op:
        batch_op.drop_column('created_at')
