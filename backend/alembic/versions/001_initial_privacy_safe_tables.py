"""initial privacy-safe tables

Revision ID: 001_initial
Revises:
Create Date: 2026-05-24
"""
from alembic import op
import sqlalchemy as sa


revision = "001_initial"
down_revision = None
branch_labels = None
depends_on = None


def _timestamps() -> list[sa.Column]:
    return [
        sa.Column("created_at", sa.DateTime(), nullable=False),
    ]


def upgrade() -> None:
    op.create_table(
        "userprofile",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("display_name", sa.String(), nullable=True),
        sa.Column("language", sa.String(), nullable=False),
        sa.Column("region", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("user_id"),
    )
    op.create_index("ix_userprofile_user_id", "userprofile", ["user_id"])

    op.create_table(
        "pregnancyprofile",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=False),
        sa.Column("pregnancy_week", sa.Integer(), nullable=False),
        sa.Column("trimester", sa.Integer(), nullable=False),
        sa.Column("care_context", sa.String(), nullable=True),
        sa.Column("known_preferences_json", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_pregnancyprofile_user_id", "pregnancyprofile", ["user_id"])

    op.create_table(
        "dailycheckin",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("mood", sa.String(), nullable=False),
        sa.Column("energy_level", sa.Integer(), nullable=False),
        sa.Column("sleep_quality", sa.Integer(), nullable=False),
        sa.Column("symptoms_json", sa.String(), nullable=False),
        sa.Column("notes_redacted", sa.String(), nullable=True),
        *_timestamps(),
    )
    op.create_index("ix_dailycheckin_user_id", "dailycheckin", ["user_id"])

    op.create_table(
        "symptomlog",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("symptom", sa.String(), nullable=False),
        sa.Column("severity", sa.String(), nullable=True),
        sa.Column("duration", sa.String(), nullable=True),
        sa.Column("free_text_redacted", sa.String(), nullable=True),
        sa.Column("safety_route", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_symptomlog_user_id", "symptomlog", ["user_id"])

    op.create_table(
        "chatlog",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("message_redacted", sa.String(), nullable=False),
        sa.Column("response_redacted", sa.String(), nullable=False),
        sa.Column("safety_route", sa.String(), nullable=False),
        sa.Column("retrieved_source_ids_json", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_chatlog_user_id", "chatlog", ["user_id"])

    op.create_table(
        "recommendationevent",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("recommendation_id", sa.String(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("reason", sa.String(), nullable=False),
        sa.Column("priority", sa.String(), nullable=False),
        sa.Column("shown_at", sa.DateTime(), nullable=False),
        sa.Column("action_taken", sa.String(), nullable=True),
    )
    op.create_index("ix_recommendationevent_user_id", "recommendationevent", ["user_id"])

    op.create_table(
        "ragsource",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("source_id", sa.String(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("source_type", sa.String(), nullable=False),
        sa.Column("evidence_level", sa.String(), nullable=False),
        sa.Column("journey_stage", sa.String(), nullable=False),
        sa.Column("week_start", sa.Integer(), nullable=True),
        sa.Column("week_end", sa.Integer(), nullable=True),
        sa.Column("trimester", sa.Integer(), nullable=True),
        sa.Column("topic", sa.String(), nullable=False),
        sa.Column("urgency", sa.String(), nullable=False),
        sa.Column("language", sa.String(), nullable=False),
        sa.Column("region", sa.String(), nullable=False),
        sa.Column("citation", sa.String(), nullable=False),
        sa.Column("reviewed_status", sa.String(), nullable=False),
        *_timestamps(),
        sa.UniqueConstraint("source_id"),
    )
    op.create_index("ix_ragsource_source_id", "ragsource", ["source_id"])

    op.create_table(
        "retrievedchunkrecord",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("chunk_id", sa.String(), nullable=False),
        sa.Column("source_id", sa.String(), nullable=False),
        sa.Column("text_preview", sa.String(), nullable=False),
        sa.Column("score", sa.Float(), nullable=False),
        sa.Column("metadata_json", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_retrievedchunkrecord_chunk_id", "retrievedchunkrecord", ["chunk_id"])
    op.create_index("ix_retrievedchunkrecord_source_id", "retrievedchunkrecord", ["source_id"])

    op.create_table(
        "safetyrouterecord",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("route", sa.String(), nullable=False),
        sa.Column("matched_terms_json", sa.String(), nullable=False),
        sa.Column("reason", sa.String(), nullable=False),
        sa.Column("recommended_action", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_safetyrouterecord_user_id", "safetyrouterecord", ["user_id"])

    op.create_table(
        "visitprep",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("visit_type", sa.String(), nullable=False),
        sa.Column("what_to_mention_json", sa.String(), nullable=False),
        sa.Column("questions_to_ask_json", sa.String(), nullable=False),
        sa.Column("preparation_reminders_json", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_visitprep_user_id", "visitprep", ["user_id"])

    op.create_table(
        "weeklysummary",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("week_start_date", sa.Date(), nullable=False),
        sa.Column("symptoms_json", sa.String(), nullable=False),
        sa.Column("mood_energy_pattern", sa.String(), nullable=False),
        sa.Column("completed_actions_json", sa.String(), nullable=False),
        sa.Column("suggested_focus", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_weeklysummary_user_id", "weeklysummary", ["user_id"])

    op.create_table(
        "consentrecord",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("consent_type", sa.String(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("version", sa.String(), nullable=False),
        sa.Column("granted_at", sa.DateTime(), nullable=True),
        sa.Column("revoked_at", sa.DateTime(), nullable=True),
    )
    op.create_index("ix_consentrecord_user_id", "consentrecord", ["user_id"])
    op.create_index("ix_consentrecord_consent_type", "consentrecord", ["consent_type"])

    op.create_table(
        "dataexportrequest",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("requested_at", sa.DateTime(), nullable=False),
        sa.Column("completed_at", sa.DateTime(), nullable=True),
        sa.Column("export_path", sa.String(), nullable=True),
    )
    op.create_index("ix_dataexportrequest_user_id", "dataexportrequest", ["user_id"])

    op.create_table(
        "datadeletionrequest",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("requested_at", sa.DateTime(), nullable=False),
        sa.Column("completed_at", sa.DateTime(), nullable=True),
        sa.Column("deletion_scope", sa.String(), nullable=False),
    )
    op.create_index("ix_datadeletionrequest_user_id", "datadeletionrequest", ["user_id"])

    op.create_table(
        "analyticsevent",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("analytics_id", sa.String(), nullable=False),
        sa.Column("event_name", sa.String(), nullable=False),
        sa.Column("event_properties_json", sa.String(), nullable=False),
        *_timestamps(),
    )
    op.create_index("ix_analyticsevent_analytics_id", "analyticsevent", ["analytics_id"])
    op.create_index("ix_analyticsevent_event_name", "analyticsevent", ["event_name"])


def downgrade() -> None:
    for table_name in [
        "analyticsevent",
        "datadeletionrequest",
        "dataexportrequest",
        "consentrecord",
        "weeklysummary",
        "visitprep",
        "safetyrouterecord",
        "retrievedchunkrecord",
        "ragsource",
        "recommendationevent",
        "chatlog",
        "symptomlog",
        "dailycheckin",
        "pregnancyprofile",
        "userprofile",
    ]:
        op.drop_table(table_name)
