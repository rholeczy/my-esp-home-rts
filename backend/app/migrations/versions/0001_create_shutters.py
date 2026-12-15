"""Create the shutters table

Migrations 0001 to 0004 are idempotent: databases created before Alembic
(by create_all and the old startup code) already contain these objects.

Revision ID: 0001
Revises:
"""
import sqlalchemy as sa
from alembic import op

from app.migrations.helpers import has_table

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    if has_table("shutters"):
        return
    op.create_table(
        "shutters",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(80), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("shutters")
