"""add daily brief records

Revision ID: 002_daily_brief_records
Revises: 001_initial
Create Date: 2026-05-24
"""
from alembic import op
import sqlalchemy as sa


revision = "002_daily_brief_records"
down_revision = "001_initial"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "dailybriefrecord",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("pregnancy_week", sa.Integer(), nullable=False),
        sa.Column("trimester", sa.Integer(), nullable=False),
        sa.Column("stage_summary_redacted", sa.String(), nullable=False),
        sa.Column("next_step_redacted", sa.String(), nullable=False),
        sa.Column("suggested_question_redacted", sa.String(), nullable=False),
        sa.Column("disclaimer", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_dailybriefrecord_user_id", "dailybriefrecord", ["user_id"])


def downgrade() -> None:
    op.drop_index("ix_dailybriefrecord_user_id", table_name="dailybriefrecord")
    op.drop_table("dailybriefrecord")
