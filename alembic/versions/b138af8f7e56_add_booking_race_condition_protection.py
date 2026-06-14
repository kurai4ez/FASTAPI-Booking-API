"""add booking race condition protection

Revision ID: b138af8f7e56
Revises: 939614670be6
Create Date: 2026-06-03 08:49:15.129207

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b138af8f7e56'
down_revision: Union[str, Sequence[str], None] = '939614670be6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist;")

    op.execute("""
        ALTER TABLE bookings
        ADD CONSTRAINT no_overlapping_bookings
        EXCLUDE USING gist (
            room_id WITH =,
            tstzrange(start_time, end_time) WITH &&
        );
    """)


def downgrade():
    op.execute("""
        ALTER TABLE bookings DROP CONSTRAINT no_overlapping_bookings;
    """)