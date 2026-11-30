"""Inspect and materialise exact Git blobs without running checkout filters."""

from __future__ import annotations

import hashlib
import os
import re
import stat
import subprocess
from pathlib import Path, PureWindowsPath


class SnapshotError(ValueError):
    """A revision could not be used as a verification input."""


def lf_chunks(file):
    """Normalise CRLF across chunk boundaries without buffering whole files."""
    tail = b""
    while chunk := file.read(65536):
        if b"\0" in chunk:
            raise ValueError("binary data cannot be normalised as text")
        chunk = tail + chunk
        tail = b"\r" if chunk.endswith(b"\r") else b""
        if tail:
            chunk = chunk[:-1]
        yield chunk.replace(b"\r\n", b"\n")
    if tail:
        yield tail


def blob_id(chunks, size: int, algorithm: str) -> bytes:
    digest = hashlib.new(algorithm, f"blob {size}\0".encode("ascii"))
    for chunk in chunks:
        digest.update(chunk)
    return digest.hexdigest().encode("ascii")


class Repository:
    def __init__(self, root: Path, executable: Path):
        self.root = root.resolve(strict=True)
        if not executable.is_absolute():
            raise SnapshotError("provide an absolute path to trusted Git with --git")
        self.git = executable.resolve(strict=True)
        if (
            not self.git.is_file() or self.git.is_relative_to(self.root)
            or (os.name == "nt" and self.git.suffix.lower() != ".exe")
        ):
            raise SnapshotError("trusted Git must be a native executable outside the candidate")
        self.env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
        self.env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
        self.trees = {}
        top = Path(os.fsdecode(self.read("rev-parse", "--show-toplevel").rstrip(b"\r\n")))
        if not top.samefile(self.root):
            raise SnapshotError("pass the root of a Git checkout")
        self.check_modes = os.name != "nt" and self.read(
            "config", "--type=bool", "--default=false", "--get", "core.filemode"
        ).strip() == b"true"
        autocrlf = self.read("config", "--default=false", "--get", "core.autocrlf").strip().lower()
        self.autocrlf = autocrlf in (b"true", b"yes", b"on", b"1", b"input")
        self.text_paths = {}

    def command(self, *args: str) -> list[str]:
        return [str(self.git), "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(self.root), *args]

    def read(self, *args: str, data: bytes | None = None) -> bytes:
        result = subprocess.run(
            self.command(*args), executable=str(self.git), env=self.env,
            stdin=subprocess.DEVNULL if data is None else None, input=data,
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60,
        )
        if result.returncode:
            raise SnapshotError(f"Git {args[0]} could not read the requested repository state")
        return result.stdout

    def require_commit(self, revision: str) -> None:
        if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", revision):
            raise SnapshotError("baseline and candidate must be full lowercase commit IDs")
        if self.read("rev-parse", "--verify", f"{revision}^{{commit}}").strip().decode("ascii") != revision:
            raise SnapshotError("expected a commit object")

    def tree(self, revision: str) -> list[tuple[bytes, bytes, bytes, list[str]]]:
        if revision in self.trees:
            return self.trees[revision]
        entries = self.read("ls-tree", "-r", "-z", "--full-tree", revision).split(b"\0")
        spellings: dict[str, str] = {}
        tree = []
        for entry in entries[:-1]:
            descriptor, relative = entry.split(b"\t", 1)
            mode, kind, oid = descriptor.split()
            if kind != b"blob" or mode not in (b"100644", b"100755"):
                raise SnapshotError("verification snapshots support regular files only, without symlinks or submodules")
            parts = relative.decode("utf-8").split("/")
            for part in parts:
                if (
                    not part or part in (".", "..") or part.casefold() == ".git"
                    or any(ord(char) < 32 or char in '<>:"\\|?*' for char in part)
                    or part.endswith((" ", ".")) or PureWindowsPath(part).is_reserved()
                ):
                    raise SnapshotError("Git tree contains a non-portable path")
            for index in range(1, len(parts) + 1):
                spelling = "/".join(parts[:index])
                if spellings.setdefault(spelling.casefold(), spelling) != spelling:
                    raise SnapshotError("Git tree contains case-colliding paths")
            tree.append((mode, oid, relative, parts))
        self.trees[revision] = tree
        return tree

    def require_current(self, candidate: str) -> None:
        if self.read("rev-parse", "HEAD").strip().decode("ascii") != candidate:
            raise SnapshotError("candidate does not match checkout HEAD; evidence for the old revision is stale")
        tree = self.tree(candidate)
        index = set(self.read("ls-files", "--stage", "-z").split(b"\0")[:-1])
        expected = {mode + b" " + oid + b" 0\t" + relative for mode, oid, relative, _ in tree}
        if index != expected or self.read("ls-files", "--others", "--exclude-standard", "-z"):
            raise SnapshotError("candidate checkout has staged or untracked changes")
        if candidate not in self.text_paths:
            self.text_paths[candidate] = self.crlf_paths([relative for _, _, relative, _ in tree])
        for mode, oid, relative, parts in tree:
            if not self.matches_checkout(
                self.root.joinpath(*parts), mode, oid, relative in self.text_paths[candidate]
            ):
                raise SnapshotError(f"candidate checkout differs from the commit at {relative.decode()!r}")

    def crlf_paths(self, paths: list[bytes]) -> set[bytes]:
        data = b"\0".join(paths) + b"\0" if paths else b""
        parts = self.read("check-attr", "--cached", "-z", "--stdin", "text", "eol", data=data).split(b"\0")
        attributes: dict[bytes, dict[bytes, bytes]] = {}
        for path, name, value in zip(parts[0:-1:3], parts[1:-1:3], parts[2:-1:3], strict=True):
            attributes.setdefault(path, {})[name] = value
        return {
            path for path, values in attributes.items() if values.get(b"text") != b"unset"
            and (self.autocrlf or values.get(b"text") in (b"set", b"auto")
                 or values.get(b"eol") in (b"lf", b"crlf"))
        }

    def matches_checkout(self, path: Path, mode: bytes, oid: bytes, allow_crlf: bool) -> bool:
        """Check raw blobs or CRLF equivalents without invoking Git's clean filters."""
        try:
            resolved = path.resolve(strict=True)
            if resolved != path or not any(parent == self.root and parent.samefile(self.root) for parent in resolved.parents):
                return False
            metadata = path.lstat()
            reparse_point = getattr(metadata, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            if not stat.S_ISREG(metadata.st_mode) or reparse_point:
                return False
            if self.check_modes and bool(metadata.st_mode & stat.S_IXUSR) != (mode == b"100755"):
                return False
            algorithm = "sha1" if len(oid) == 40 else "sha256"
            with path.open("rb") as file:
                if blob_id(iter(lambda: file.read(65536), b""), metadata.st_size, algorithm) == oid:
                    return True
                if not allow_crlf:
                    return False
                file.seek(0)
                normalised_size = sum(map(len, lf_chunks(file)))
                if normalised_size == metadata.st_size:
                    return False
                file.seek(0)
                return blob_id(lf_chunks(file), normalised_size, algorithm) == oid
        except (OSError, RuntimeError, ValueError):
            return False

    def materialise(self, revision: str, destination: Path) -> None:
        tree = self.tree(revision)
        destination.mkdir()
        with subprocess.Popen(
            self.command("cat-file", "--batch"), executable=str(self.git), env=self.env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        ) as git:
            try:
                for mode, oid, _, parts in tree:
                    target = destination.joinpath(*parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    self.write_blob(git, oid, target)
                    if mode == b"100755" and os.name != "nt":
                        target.chmod(0o755)
            finally:
                git.stdin.close()
            if git.wait(timeout=5):
                raise SnapshotError("Git could not materialise the requested tree")

    @staticmethod
    def write_blob(git: subprocess.Popen, oid: bytes, target: Path) -> None:
        git.stdin.write(oid + b"\n")
        git.stdin.flush()
        header = git.stdout.readline(256).split()
        if len(header) != 3 or header[:2] != [oid, b"blob"]:
            raise SnapshotError("Git blob is missing or could not be read")
        remaining = int(header[2])
        algorithm = "sha1" if len(oid) == 40 else "sha256"
        digest = hashlib.new(algorithm, f"blob {remaining}\0".encode("ascii"))
        with target.open("xb") as output:
            while remaining:
                data = git.stdout.read(min(remaining, 65536))
                if not data:
                    raise SnapshotError("Git returned an incomplete blob")
                output.write(data)
                digest.update(data)
                remaining -= len(data)
        if git.stdout.read(1) != b"\n" or digest.hexdigest().encode("ascii") != oid:
            raise SnapshotError("Git returned an invalid blob")
