"""Add the user email and avatar

Revision ID: 0004
Revises: 0003
"""
import sqlalchemy as sa
from alembic import op

from app.migrations.helpers import has_column

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not has_column("users", "email"):
        op.add_column("users", sa.Column("email", sa.String(254), nullable=True))
        op.create_index("ix_users_email", "users", ["email"], unique=True)
    if not has_column("users", "avatar"):
        op.add_column("users", sa.Column("avatar", sa.LargeBinary(), nullable=True))


def downgrade() -> None:
    op.drop_column("users", "avatar")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_column("users", "email")
