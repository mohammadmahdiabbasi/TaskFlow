"""add database check constraints

Revision ID: b69126c25431
Revises: 7bde374ae89b
Create Date: 2026-12-26 01:46:25.333098

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b69126c25431'
down_revision: Union[str, Sequence[str], None] = '7bde374ae89b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table("users") as batch_op:
        batch_op.create_check_constraint(
            "ck_users_username_not_empty",
            "length(trim(username)) > 0"
        )

    with op.batch_alter_table("tasks") as batch_op:
        batch_op.create_check_constraint(
            "ck_tasks_title_not_empty",
            "length(trim(title)) > 0"
        )
        batch_op.create_check_constraint(
            "ck_tasks_valid_status",
            "status IN ('Pending', 'In_Progress', 'Completed')"
        )


def downgrade() -> None:
    with op.batch_alter_table("tasks") as batch_op:
        batch_op.drop_constraint(
            "ck_tasks_valid_status",
            type_="check"
        )
        batch_op.drop_constraint(
            "ck_tasks_title_not_empty",
            type_="check"
        )

    with op.batch_alter_table("users") as batch_op:
        batch_op.drop_constraint(
            "ck_users_username_not_empty",
            type_="check"
        )