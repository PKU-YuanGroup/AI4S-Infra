"""Shared API and CLI schemas for AI4Science HPC."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

JobState = Literal[
    "submitted",
    "submission_unconfirmed",
    "queued",
    "running",
    "cancel_requested",
    "completed",
    "failed",
    "cancelled",
    "unknown",
]

ResultStatus = Literal["success", "partial", "failed"]


class ResultEnvelope(BaseModel):
    """Stable JSON envelope emitted by the CLI with ``--json``."""

    ok: bool
    status: ResultStatus = "success"
    summary: str = ""
    data: dict[str, Any] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
    errors: list[dict[str, Any]] = Field(default_factory=list)


class ApiError(BaseModel):
    code: str
    message: str
    data: dict[str, Any] = Field(default_factory=dict)


class ServicesHealth(BaseModel):
    status: str = "ok"
    version: str = ""


# ---------------------------------------------------------------------------
# Discovery and catalogs
# ---------------------------------------------------------------------------


class CenterSummary(BaseModel):
    model_config = ConfigDict(extra="ignore")

    cluster_id: str
    cluster_name: str = ""
    available: bool = True
    queue_names: list[str] = Field(default_factory=list)
    software_keys: list[str] = Field(default_factory=list)
    software_count: int = 0


class DiscoverResponse(BaseModel):
    centers: list[CenterSummary] = Field(default_factory=list)
    software_keys: list[str] = Field(default_factory=list)
    catalog_version: int = 1
    catalog_profile: str = ""
    warnings: list[str] = Field(default_factory=list)


class ComputeResourcesResponse(BaseModel):
    cluster_id: str
    cluster_name: str = ""
    remote_user: str = ""
    home_path: str = ""
    queues: list[dict[str, Any]] = Field(default_factory=list)
    user_limits: dict[str, Any] = Field(default_factory=dict)


class SoftwareItem(BaseModel):
    model_config = ConfigDict(extra="allow")

    key: str = ""
    name: str = ""
    package: str = ""
    launch_path: str = ""
    environment_setup: list[str] = Field(default_factory=list)
    glibc_version: str = ""
    requires_exclusive: bool = False
    aliases: list[str] = Field(default_factory=list)
    cluster_id: str = ""
    cluster_name: str = ""


class SoftwareResponse(BaseModel):
    query: str = ""
    cluster_id: str | None = None
    total: int = 0
    offset: int = 0
    limit: int = 20
    has_more: bool = False
    items: list[SoftwareItem] = Field(default_factory=list)
    catalog_version: int = 1
    catalog_profile: str = ""


# ---------------------------------------------------------------------------
# Uploads
# ---------------------------------------------------------------------------


class UploadCreateRequest(BaseModel):
    file_name: str
    size_bytes: int = Field(ge=0)
    chunk_size: int | None = Field(default=None, ge=1)
    cluster_id: str = ""


class UploadCreateResponse(BaseModel):
    upload_id: str
    chunk_size: int
    total_chunks: int
    received_chunks: list[int] = Field(default_factory=list)
    status: str = "uploading"
    resume: bool = False


class UploadStatusResponse(BaseModel):
    upload_id: str
    file_name: str
    size_bytes: int
    chunk_size: int
    total_chunks: int
    received_chunks: list[int] = Field(default_factory=list)
    status: str = "uploading"
    file_ref: str = ""
    remote_path: str = ""
    cluster_id: str = ""


class UploadCompleteResponse(BaseModel):
    upload_id: str
    file_ref: str
    remote_path: str
    file_name: str
    size_bytes: int
    cluster_id: str


# ---------------------------------------------------------------------------
# Jobs
# ---------------------------------------------------------------------------


class InputFileRef(BaseModel):
    file_ref: str
    target_name: str = ""


class JobSubmitRequest(BaseModel):
    command: str
    nodes: int = Field(default=1, ge=1)
    cpus_per_node: int = Field(default=1, ge=1)
    gpus_per_node: int = Field(default=0, ge=0)
    dcus_per_node: int = Field(default=0, ge=0)
    wall_time: str = "01:00:00"
    job_name: str = "ai4science-job"
    cluster_id: str = ""
    queue: str = ""
    software_key: str = ""
    glibc_version: str = ""
    exclusive: bool = False
    input_files: list[InputFileRef] = Field(default_factory=list)


class JobSubmitResponse(BaseModel):
    job_id: str
    state: JobState = "submitted"
    cluster_id: str = ""
    cluster_name: str = ""
    queue: str = ""
    work_dir: str = ""
    external_job_id: str = ""
    input_files: list[dict[str, Any]] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class JobSummary(BaseModel):
    job_id: str
    cluster_id: str = ""
    cluster_name: str = ""
    queue: str = ""
    job_name: str = ""
    state: str = "submitted"
    nodes: int = 1
    cpus_per_node: int = 1
    gpus_per_node: int = 0
    dcus_per_node: int = 0
    wall_time: str = ""
    command: str = ""
    created_at: str | None = None
    updated_at: str | None = None
    last_error: str = ""


class JobStatusResponse(JobSummary):
    is_terminal: bool = False
    work_dir: str = ""
    external_job_id: str = ""
    scheduler_options: str = ""
    exclusive: bool = False
    cancel_requested: bool = False
    remote_detail: dict[str, Any] = Field(default_factory=dict)
    queue_wait: dict[str, Any] = Field(default_factory=dict)


class JobListResponse(BaseModel):
    jobs: list[JobSummary] = Field(default_factory=list)
    total: int = 0
    page: int = 1
    page_size: int = 20


class JobLogsResponse(BaseModel):
    job_id: str
    path: str = ""
    stream: str = "stdout"
    content: str = ""
    page: int = 1
    total_bytes: int = 0
    has_more: bool = False
    warnings: list[str] = Field(default_factory=list)


class JobFilesResponse(BaseModel):
    job_id: str
    path: str = "."
    files: list[dict[str, Any]] = Field(default_factory=list)
    start: int = 0
    limit: int = 100
    truncated: bool = False


class CancelJobResponse(BaseModel):
    job_id: str
    state: str = "cancel_requested"
    is_terminal: bool = False
    message: str = ""


class QuotaResponse(BaseModel):
    state: str = "ok"
    points: int | None = None
    message: str = ""
