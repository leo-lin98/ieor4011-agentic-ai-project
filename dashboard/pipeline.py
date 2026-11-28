"""Launch one bounded non-sports run at a time from the local dashboard."""
import os
import re
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

from collector.auth import load_env
from collector.config import DATA, ROOT


class PipelineRuns:
    def __init__(self):
        self._lock = threading.Lock()
        self._process = None
        self._output = None
        self._dry_run = True

    def start(self, options):
        if not isinstance(options, dict):
            raise ValueError("Expected a JSON object with run options.")
        query_id = options.get("query_id", "")
        queries = options.get("queries", 3)
        limit = options.get("candidate_limit", 3)
        dry_run = options.get("dry_run", True)
        if not isinstance(query_id, str) or (query_id and not re.fullmatch(r"POLYUS:[\w.-]{1,100}", query_id, re.ASCII)):
            raise ValueError("Enter a Polymarket US event ID starting with POLYUS:.")
        if type(queries) is not int or not 1 <= queries <= 10:
            raise ValueError("Choose between one and ten query events.")
        if type(limit) is not int or limit not in (3, 10):
            raise ValueError("Choose a candidate limit of 3 or 10.")
        if type(dry_run) is not bool:
            raise ValueError("Choose retrieval only or full review.")

        env = os.environ.copy()
        if not dry_run:
            key = env.get("OPENAI_API_KEY") or load_env().get("OPENAI_API_KEY")
            if not key:
                raise ValueError("Set OPENAI_API_KEY in the environment or .env before running a full review.")
            env["OPENAI_API_KEY"] = key

        with self._lock:
            if self._process is not None and self._process.poll() is None:
                raise RuntimeError("A non-sports run is already in progress.")
            base = DATA / "non_sports_runs"
            base.mkdir(parents=True, exist_ok=True)
            output = Path(tempfile.mkdtemp(prefix="dashboard-", dir=base))
            command = [sys.executable, "-m", "judge", "pipeline", "--data-dir", str(DATA),
                       "--output-dir", str(output), "--cache", str(DATA / "embeddings" / "events.sqlite3"),
                       "--candidate-limit", str(limit)]
            command.extend(["--query-id", query_id] if query_id else ["--queries", str(queries)])
            if dry_run:
                command.append("--dry-run")
            with (output / "pipeline.log").open("wb") as log:
                self._process = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
            self._output, self._dry_run = output, dry_run

    def _run_dir(self):
        return next(self._output.glob("run-*"), None)

    def status(self):
        with self._lock:
            if self._process is None:
                return {"state": "idle"}
            code = self._process.poll()
            run = self._run_dir()
            result = {"state": "running", "stage": "Retrieving event candidates"}
            if run is not None and (run / "candidates.json").exists() and not self._dry_run:
                result["stage"] = "Proposing contract matches"
                if (run / "pairs.json").exists():
                    result["stage"] = "Reviewing settlement rules"
            if code == 0:
                result.update(state="complete", stage="Retrieval complete" if self._dry_run else "Review complete")
                result["candidates"] = bool(run and (run / "candidates.json").is_file())
                result["audit"] = bool(run and next(run.glob("proposals/*/audit.jsonl"), None))
                result["reviews"] = bool(run and (run / "reviews.json").is_file())
            elif code is not None:
                # The child can log provider errors that contain credential details.
                # Surface known failures without returning arbitrary subprocess output.
                log = self._output / "pipeline.log"
                with log.open("rb") as stream:
                    stream.seek(max(0, log.stat().st_size - 16384))
                    tail = stream.read()
                message = "Run failed. See the local pipeline log."
                if b"Error code: 401" in tail or b"AuthenticationError" in tail:
                    message = "OpenAI rejected the configured credential (HTTP 401)."
                elif b"Expected non-sports Polymarket US events" in tail:
                    message = "That event is outside the saved Polymarket US non-sports snapshot."
                result.update(state="failed", stage=message)
            result["directory"] = str(run or self._output)
            result["log"] = str(self._output / "pipeline.log")
            return result

    def artifact(self, name):
        with self._lock:
            if self._process is None or self._process.poll() != 0:
                return None
            run = self._run_dir()
            if run is None:
                return None
            if name == "reviews":
                return run / "reviews.json"
            if name == "candidates":
                return run / "candidates.json"
            if name == "audit":
                return next(run.glob("proposals/*/audit.jsonl"), None)
            return None
