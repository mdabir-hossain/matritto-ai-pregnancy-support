"""add audit events

Revision ID: 004_audit_events
Revises: 003_timeline_items
Create Date: 2026-05-29
"""
from alembic import op
import sqlalchemy as sa


revision = "004_audit_events"
down_revision = "003_timeline_items"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "auditevent",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("event_type", sa.String(), nullable=False),
        sa.Column("actor_user_id", sa.String(), nullable=False),
        sa.Column("subject_id", sa.String(), nullable=True),
        sa.Column("item_id", sa.Integer(), nullable=False),
        sa.Column("changed_fields_json", sa.String(), nullable=False, server_default="[]"),
        sa.Column("redaction_status", sa.String(), nullable=False, server_default="metadata_only_no_raw_health_text"),
        sa.Column("request_source", sa.String(), nullable=False, server_default="api"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_auditevent_event_type", "auditevent", ["event_type"])
    op.create_index("ix_auditevent_actor_user_id", "auditevent", ["actor_user_id"])
    op.create_index("ix_auditevent_subject_id", "auditevent", ["subject_id"])
    op.create_index("ix_auditevent_item_id", "auditevent", ["item_id"])


def downgrade() -> None:
    op.drop_index("ix_auditevent_item_id", table_name="auditevent")
    op.drop_index("ix_auditevent_subject_id", table_name="auditevent")
    op.drop_index("ix_auditevent_actor_user_id", table_name="auditevent")
    op.drop_index("ix_auditevent_event_type", table_name="auditevent")
    op.drop_table("auditevent")
