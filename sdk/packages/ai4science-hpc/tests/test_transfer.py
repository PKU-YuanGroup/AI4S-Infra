from __future__ import annotations

import pytest
from ai4science_hpc.output import CliError
from ai4science_hpc.transfer import download_dir, list_tree, upload_file


class FakeClient:
    def __init__(self, received: list[int] | None = None):
        self.chunks: list[tuple[int, bytes]] = []
        self.received = received or []

    def create_upload(self, *, file_name, size_bytes, chunk_size=None):
        return {"upload_id": "u1", "chunk_size": 4, "total_chunks": 3}

    def get_upload(self, _upload_id):
        return {
            "upload_id": "u1",
            "file_name": "data.bin",
            "size_bytes": 9,
            "chunk_size": 4,
            "total_chunks": 3,
            "received_chunks": self.received,
        }

    def upload_chunk(self, _upload_id, index, content):
        self.chunks.append((index, content))
        return {"received_chunks": [index]}

    def complete_upload(self, _upload_id):
        return {
            "upload_id": "u1",
            "file_ref": "hpc-file-1",
            "remote_path": "/remote/data.bin",
            "file_name": "data.bin",
            "size_bytes": 9,
            "cluster_id": "20057",
        }


def test_upload_chunks_and_resume(tmp_path):
    path = tmp_path / "data.bin"
    path.write_bytes(b"123456789")

    fake = FakeClient()
    result = upload_file(fake, path, concurrency=2)
    assert sorted(fake.chunks) == [(1, b"1234"), (2, b"5678"), (3, b"9")]
    assert result["file_ref"] == "hpc-file-1"

    resumed = FakeClient(received=[1, 2])
    upload_file(resumed, path, resume_upload_id="u1")
    assert resumed.chunks == [(3, b"9")]


def test_resume_rejects_different_file(tmp_path):
    path = tmp_path / "data.bin"
    path.write_bytes(b"123456789")

    class MismatchedClient(FakeClient):
        def get_upload(self, _upload_id):
            value = super().get_upload(_upload_id)
            value["file_name"] = "other.bin"
            return value

    with pytest.raises(CliError) as exc_info:
        upload_file(MismatchedClient(), path, resume_upload_id="u1")
    assert exc_info.value.code == "ResumeMismatch"


def test_upload_reuses_partial_upload_from_create(tmp_path):
    path = tmp_path / "data.bin"
    path.write_bytes(b"123456789")

    class ReusingClient(FakeClient):
        def create_upload(self, *, file_name, size_bytes, chunk_size=None):
            del file_name, size_bytes, chunk_size
            return {
                "upload_id": "u1",
                "chunk_size": 4,
                "total_chunks": 3,
                "received_chunks": [1, 2],
                "resume": True,
            }

    client = ReusingClient()
    result = upload_file(client, path)

    assert client.chunks == [(3, b"9")]
    assert result["resumed"] is True


class DownloadResponse:
    status_code = 200

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def iter_bytes(self, chunk_size=1):
        del chunk_size
        yield b"data"


class PathTraversalClient:
    def list_files(self, job_id, *, path="", start=0, limit=500):
        del job_id, path, start, limit
        return {
            "files": [
                {
                    "name": "evil.txt",
                    "relative_path": "../evil.txt",
                    "path": "/remote/evil.txt",
                }
            ]
        }

    def stream_download(self, job_id, remote_path):
        del job_id, remote_path
        return DownloadResponse()


def test_download_dir_rejects_path_escape(tmp_path):
    out_dir = tmp_path / "downloads"
    result = download_dir(PathTraversalClient(), "job", "", out_dir=out_dir, archive_format="none")

    assert result["errors"]
    assert not (tmp_path / "evil.txt").exists()
    assert not (out_dir / "evil.txt").exists()


class PaginatedClient:
    def __init__(self):
        self.starts: list[int] = []

    def list_files(self, job_id, *, path="", start=0, limit=500):
        del job_id, path, limit
        self.starts.append(start)
        total = 600
        return {
            "files": [
                {
                    "name": f"file-{index}.txt",
                    "relative_path": f"file-{index}.txt",
                    "path": f"/remote/file-{index}.txt",
                }
                for index in range(start, min(start + 500, total))
            ]
        }


def test_list_tree_paginates_large_directories():
    client = PaginatedClient()
    files = list_tree(client, "job", "")
    assert len(files) == 600
    assert client.starts == [0, 500]
