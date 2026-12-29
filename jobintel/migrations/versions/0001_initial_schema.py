"""Create the 13 v1 data-design tables.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-12-30
"""
from __future__ import annotations

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql as pg

revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None

C = sa.Column
T = sa.Text
INT = sa.Integer
BI = sa.BigInteger
JSONB = pg.JSONB


def dt() -> sa.DateTime:
    return sa.DateTime(timezone=True)


def uuid_type() -> pg.UUID:
    return pg.UUID(as_uuid=True)


def upgrade() -> None:
    op.create_table(
        "sources",
        C("id", INT(), primary_key=True),
        C("name", T(), nullable=False, unique=True),
        C("adapter", T(), nullable=False),
        C("base_url", T(), nullable=False),
        C("enabled", sa.Boolean(), nullable=False, server_default=sa.true()),
        C("rate_limit_per_min", INT(), nullable=False, server_default="30"),
        C("consecutive_failures", INT(), nullable=False, server_default="0"),
        C("last_success_at", dt()),
        sa.CheckConstraint(
            "rate_limit_per_min > 0",
            name="ck_sources_rate_limit_positive",
        ),
    )
    op.create_table(
        "runs",
        C("id", uuid_type(), primary_key=True),
        C("started_at", dt(), nullable=False),
        C("finished_at", dt()),
        C("trigger", sa.String(20), nullable=False),
        C("status", sa.String(20), nullable=False, server_default="running"),
        C("stats", JSONB(), nullable=False, server_default=sa.text("'{}'::jsonb")),
        C("error_summary", T()),
        sa.CheckConstraint(
            "trigger IN ('schedule','manual','retry')",
            name="ck_runs_trigger",
        ),
        sa.CheckConstraint(
            "status IN ('running','success','degraded','failed')",
            name="ck_runs_status",
        ),
    )
    op.create_table(
        "companies",
        C("id", INT(), primary_key=True),
        C("name", T(), nullable=False),
        C("normalized_name", T(), nullable=False, unique=True),
        C("is_blacklisted", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "candidates",
        C("id", INT(), primary_key=True),
        C("display_name", T(), nullable=False),
        C("skills", JSONB(), nullable=False),
        C(
            "years_experience",
            sa.Numeric(5, 2),
            nullable=False,
            server_default="0",
        ),
        C("preferred_cities", pg.ARRAY(T()), nullable=False, server_default="{}"),
        C("languages", JSONB(), nullable=False, server_default=sa.text("'{}'::jsonb")),
        C("updated_at", dt(), nullable=False),
    )
    op.create_table(
        "source_runs",
        C("id", INT(), primary_key=True),
        C("run_id", uuid_type(), sa.ForeignKey("runs.id"), nullable=False),
        C("source_id", INT(), sa.ForeignKey("sources.id"), nullable=False),
        C("fetched", INT(), nullable=False, server_default="0"),
        C("new", INT(), nullable=False, server_default="0"),
        C("rejected", INT(), nullable=False, server_default="0"),
        C("status", sa.String(20), nullable=False),
        C("error_text", T()),
        C("duration_ms", INT(), nullable=False, server_default="0"),
        sa.UniqueConstraint("run_id", "source_id", name="uq_source_runs_run_source"),
        sa.CheckConstraint(
            "status IN ('ok','partial','error')",
            name="ck_source_runs_status",
        ),
    )
    op.create_table(
        "raw_snapshots",
        C("id", INT(), primary_key=True),
        C("source_id", INT(), sa.ForeignKey("sources.id"), nullable=False),
        C("url", T(), nullable=False),
        C("url_hash", sa.String(64), nullable=False),
        C("http_status", INT()),
        C("content_hash", sa.String(64), nullable=False),
        C("storage_key", T()),
        C("storage_status", sa.String(20), nullable=False, server_default="pending"),
        C("fetched_at", dt(), nullable=False),
        sa.UniqueConstraint(
            "source_id",
            "url_hash",
            "content_hash",
            name="uq_raw_snapshots_source_url_content",
        ),
        sa.CheckConstraint(
            "storage_status IN ('pending','stored','failed')",
            name="ck_raw_snapshots_storage_status",
        ),
    )
    op.create_table(
        "jobs",
        C("id", BINT(), sa.Identity(), primary_key=True),
        C("canonical_key", T(), nullable=False, unique=True),
        C("title", T(), nullable=False),
        C("company_id", INT(), sa.ForeignKey("companies.id"), nullable=False),
        C("source_id", INT(), sa.ForeignKey("sources.id"), nullable=False),
        C("city", sa.String(30), nullable=False),
        C("work_mode", sa.String(20), nullable=False),
        C("seniority", sa.String(20), nullable=False),
        C("employment_type", sa.String(20), nullable=False),
        C("posted_at", dt()),
        C("deadline_at", dt()),
        C("first_seen_at", dt(), nullable=False),
        C("last_seen_at", dt(), nullable=False),
        C("status", sa.String(20), nullable=False, server_default="unknown"),
        C("reject_reason", sa.String(50)),
        C("url", T(), nullable=False),
        C("description_text", T(), nullable=False),
        sa.CheckConstraint(
            "status IN ('active','expired','unknown')",
            name="ck_jobs_status",
        ),
        sa.CheckConstraint(
            "city IN ('cairo','giza','alex','remote','other')",
            name="ck_jobs_city",
        ),
        sa.CheckConstraint(
            "seniority IN ('intern','junior','mid','senior','unknown')",
            name="ck_jobs_seniority",
        ),
    )
    op.create_index(
        "ix_jobs_source_last_seen",
        "jobs",
        ["source_id", "last_seen_at"],
    )
    op.create_index(
        "ix_jobs_status_posted",
        "jobs",
        ["status", sa.text("posted_at DESC")],
    )
    op.create_table(
        "job_duplicates",
        C(
            "job_id",
            BINT(),
            sa.ForeignKey("jobs.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        C(
            "duplicate_of",
            BINT(),
            sa.ForeignKey("jobs.id", ondelete="CASCADE"),
            nullable=False,
        ),
        C("similarity", sa.Numeric(4, 3), nullable=False),
        C("detected_at", dt(), nullable=False),
        sa.CheckConstraint(
            "similarity >= 0 AND similarity <= 1",
            name="ck_job_duplicates_similarity",
        ),
    )
    op.create_table(
        "scores",
        C("id", BINT(), sa.Identity(), primary_key=True),
        C("job_id", BINT(), sa.ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False),
        C("candidate_id", INT(), sa.ForeignKey("candidates.id"), nullable=False),
        C("score", sa.Numeric(5, 2), nullable=False),
        C("subscores", JSONB(), nullable=False),
        C("reasons", JSONB(), nullable=False),
        C("model_version", T(), nullable=False),
        C("created_at", dt(), nullable=False),
        sa.CheckConstraint("score >= 0 AND score <= 100", name="ck_scores_range"),
    )
    op.create_index("ix_scores_job_candidate", "scores", ["job_id", "candidate_id"])
    op.create_table(
        "decisions",
        C(
            "job_id",
            BINT(),
            sa.ForeignKey("jobs.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        C("candidate_id", INT(), sa.ForeignKey("candidates.id"), primary_key=True),
        C("action", sa.String(20), nullable=False),
        C("decided_at", dt(), nullable=False),
        C("note", T()),
        sa.CheckConstraint(
            "action IN ('applied','skipped','expired')",
            name="ck_decisions_action",
        ),
    )
    op.create_table(
        "notifications",
        C("id", BINT(), sa.Identity(), primary_key=True),
        C("job_id", BINT(), sa.ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False),
        C("candidate_id", INT(), sa.ForeignKey("candidates.id"), nullable=False),
        C("run_id", uuid_type(), sa.ForeignKey("runs.id"), nullable=False),
        C("channel", sa.String(20), nullable=False, server_default="telegram"),
        C("sent_at", dt()),
        C("status", sa.String(20), nullable=False),
        C("error_text", T()),
        sa.UniqueConstraint(
            "job_id",
            "candidate_id",
            name="uq_notifications_job_candidate",
        ),
        sa.CheckConstraint(
            "status IN ('sent','failed')",
            name="ck_notifications_status",
        ),
    )
    op.create_table(
        "dead_letter",
        C("id", BINT(), sa.Identity(), primary_key=True),
        C("run_id", uuid_type(), sa.ForeignKey("runs.id"), nullable=False),
        C("source_id", INT(), sa.ForeignKey("sources.id"), nullable=False),
        C("payload", JSONB(), nullable=False),
        C("error", T(), nullable=False),
        C("retry_count", INT(), nullable=False, server_default="0"),
        C("next_retry_at", dt()),
    )
    op.create_table(
        "audit_log",
        C("id", BINT(), sa.Identity(), primary_key=True),
        C("actor", sa.String(20), nullable=False),
        C("action", T(), nullable=False),
        C("target", T(), nullable=False),
        C("meta", JSONB(), nullable=False, server_default=sa.text("'{}'::jsonb")),
        C("created_at", dt(), nullable=False),
    )


def downgrade() -> None:
    table_names = (
        "audit_log",
        "dead_letter",
        "notifications",
        "decisions",
        "scores",
        "job_duplicates",
        "jobs",
        "raw_snapshots",
        "source_runs",
        "candidates",
        "companies",
        "runs",
        "sources",
    )
    for table in table_names:
        op.drop_table(table)
