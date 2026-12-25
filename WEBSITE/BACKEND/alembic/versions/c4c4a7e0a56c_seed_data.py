"""seed data

Revision ID: c4c4a7e0a56c
Revises: d7e1114aab09
Create Date: 2026-12-24 09:01:22.712054

"""
from typing import Sequence, Union
from seed import runner as RunnerService


# revision identifiers, used by Alembic.
revision: str = 'c4c4a7e0a56c'
down_revision: Union[str, Sequence[str], None] = 'd7e1114aab09'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    RunnerService.run_all_seeds()

def downgrade() -> None:
    """Downgrade schema."""
    RunnerService.run_downgrade()

