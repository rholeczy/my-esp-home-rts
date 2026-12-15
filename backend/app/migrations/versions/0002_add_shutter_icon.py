"""Add the shutter icon

Revision ID: 0002
Revises: 0001
"""
import sqlalchemy as sa
from alembic import op

from app.migrations.helpers import has_column

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if has_column("shutters", "icon"):
        return
    op.add_column(
        "shutters",
        sa.Column("icon", sa.String(40), nullable=False, server_default="blinds"),
    )


def downgrade() -> None:
    op.drop_column("shutters", "icon")
