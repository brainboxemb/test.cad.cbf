"""Replace a generated output branch without retaining old files."""

import argparse
import os
import subprocess
import tempfile
from pathlib import Path


def publish(folder: Path, branch: str = "build/main") -> None:
    """Use a separate git index so that publishing cannot modify source files."""
    if branch not in {"build/main", "gh-pages"}:
        raise ValueError(f"Not an output branch: {branch}")
    if not (folder / "README.md").is_file():
        raise ValueError("No report to publish")
    with tempfile.TemporaryDirectory() as temporary:
        env = {
            **os.environ,
            "GIT_INDEX_FILE": str(Path(temporary) / "index"),
            "GIT_AUTHOR_NAME": "github-actions[bot]",
            "GIT_AUTHOR_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
            "GIT_COMMITTER_NAME": "github-actions[bot]",
            "GIT_COMMITTER_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
        }

        def git(*args):
            return subprocess.check_output(["git", *args], env=env, text=True).strip()

        git(f"--work-tree={folder.resolve()}", "add", "--all", "--force", ".")
        commit = git("commit-tree", git("write-tree"), "-m", "Qualification results")
        git("push", "--force", "origin", f"{commit}:refs/heads/{branch}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=Path("build/output"))
    parser.add_argument("branch", nargs="?", default="build/main")
    args = parser.parse_args()
    publish(args.folder, args.branch)
