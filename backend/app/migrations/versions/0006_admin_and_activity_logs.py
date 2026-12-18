"""Add the admin flag and the activity logs

Revision ID: 0006
Revises: 0005
"""
import sqlalchemy as sa
from alembic import op

from app.migrations.helpers import has_column, has_table

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not has_column("users", "is_admin"):
        op.add_column("users", sa.Column("is_admin", sa.Boolean(), nullable=False, server_default=sa.false()))
        # Before roles existed, the first account was the admin.
        users = sa.table("users", sa.column("id", sa.Integer), sa.column("is_admin", sa.Boolean))
        first = sa.select(sa.func.min(users.c.id)).scalar_subquery()
        op.execute(users.update().where(users.c.id == first).values(is_admin=True))

    if not has_table("activity_logs"):
        op.create_table(
            "activity_logs",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("level", sa.String(10), nullable=False),
            sa.Column("category", sa.String(20), nullable=False),
            sa.Column("message", sa.String(500), nullable=False),
            sa.Column("username", sa.String(64), nullable=True),
        )
        op.create_index("ix_activity_logs_created_at", "activity_logs", ["created_at"])


def downgrade() -> None:
    op.drop_index("ix_activity_logs_created_at", table_name="activity_logs")
    op.drop_table("activity_logs")
    op.drop_column("users", "is_admin")
