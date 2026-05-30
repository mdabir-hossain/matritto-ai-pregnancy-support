"""add timeline items

Revision ID: 003_timeline_items
Revises: 002_daily_brief_records
Create Date: 2026-05-29
"""
from alembic import op
import sqlalchemy as sa


revision = "003_timeline_items"
down_revision = "002_daily_brief_records"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("visitprep", sa.Column("visit_summary_json", sa.String(), nullable=False, server_default="{}"))
    op.add_column("visitprep", sa.Column("generated_at", sa.String(), nullable=True))
    op.create_table(
        "timelineitem",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("stage", sa.String(), nullable=False),
        sa.Column("pregnancy_week", sa.Integer(), nullable=True),
        sa.Column("baby_age", sa.String(), nullable=True),
        sa.Column("country", sa.String(), nullable=False),
        sa.Column("concern_redacted", sa.String(), nullable=False),
        sa.Column("risk_level", sa.String(), nullable=False),
        sa.Column("generated_summary_redacted", sa.String(), nullable=False),
        sa.Column("source_answer_id", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_timelineitem_user_id", "timelineitem", ["user_id"])


def downgrade() -> None:
    op.drop_index("ix_timelineitem_user_id", table_name="timelineitem")
    op.drop_table("timelineitem")
    op.drop_column("visitprep", "generated_at")
    op.drop_column("visitprep", "visit_summary_json")
