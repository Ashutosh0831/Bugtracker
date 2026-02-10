"""assginee -> assignee

Revision ID: c859ff764577
Revises: 7f5950825099
Create Date: 2026-01-31 17:54:46.311323

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c859ff764577'
down_revision: Union[str, Sequence[str], None] = '7f5950825099'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Rename column in Tickets table
    op.alter_column("Tickets", "assginee_id", new_column_name="assignee_id")

def downgrade() -> None:
    # Rollback: rename column back
    op.alter_column("Tickets", "assignee_id", new_column_name="assginee_id")
