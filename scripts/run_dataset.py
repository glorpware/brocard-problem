"""Run experiment scripts from the conversation and store their CSV output as SQLite.

The scripts of one folder are copied to a temporary directory and run there with the
current Python, so nothing is written into the repository. Every CSV they produce
becomes a table of one database; tables are compared with the conversation's CSV files
when a reference folder is given.

    uv run python scripts/run_dataset.py --scripts scripts/modular/ed02 \
        --output ../results/NAME --reference DIR "script.py ARGS" "other.py ARGS"
"""

# --- Imports --- #
import argparse
import csv
import hashlib
import re
import shlex
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

# --- Configuration --- #
FORMAT_VERSION = 1
MAX_SQLITE_INTEGER = 2**63 - 1
LOG_TAIL_CHARACTERS = 1500


# --- Converting --- #


################################################################
def column_type(values: list[str]) -> str:
    """Return INTEGER if every value is an integer that SQLite can hold, else TEXT."""
    for value in values:
        if value and not (
            re.fullmatch(r"-?\d{1,19}", value) and abs(int(value)) <= MAX_SQLITE_INTEGER
        ):
            return "TEXT"
    return "INTEGER"


################################################################
def load_csv(path: Path) -> tuple[list[str], list[list[str]]]:
    """Return the header and rows of a CSV file."""
    with path.open(newline="") as handle:
        rows = list(csv.reader(handle))
    return rows[0], rows[1:]


################################################################
def store_table(connection: sqlite3.Connection, name: str, path: Path) -> int:
    """Create table `name` from a CSV file and return its row count."""
    header, rows = load_csv(path)
    columns = []
    for position, title in enumerate(header):
        kind = column_type([row[position] for row in rows])
        columns.append(f'"{title}" {kind}')
    connection.execute(f'CREATE TABLE "{name}" ({", ".join(columns)})')
    marks = ", ".join("?" for _ in header)
    connection.executemany(
        f'INSERT INTO "{name}" VALUES ({marks})',
        [[value or None for value in row] for row in rows],
    )
    return len(rows)


# --- Running --- #


################################################################
def run(
    scripts: Path,
    commands: list[str],
    output: Path,
    reference: Path | None,
    inputs: list[Path],
) -> list[str]:
    """Run the commands and write the database; return report lines."""
    database = output / f"{output.name}.sqlite3"
    if database.exists():
        raise FileExistsError(f"{database} already exists")
    report: list[str] = []
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary)
        for script in scripts.glob("*.py"):
            shutil.copy(script, work / script.name)
        for given in inputs:
            shutil.copy(given, work / given.name)
        for command in commands:
            done = subprocess.run(
                [sys.executable, *shlex.split(command)],
                cwd=work,
                capture_output=True,
                text=True,
                check=False,
            )
            tail = (done.stdout + done.stderr)[-LOG_TAIL_CHARACTERS:]
            report.append(f"$ python {command}\nexit {done.returncode}\n{tail}")
            if done.returncode != 0:
                raise RuntimeError("\n".join(report))
        output.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(database)
        with connection:
            connection.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)")
            meta = {"format_version": str(FORMAT_VERSION)}
            meta["commands"] = "\n".join(commands)
            for given in inputs:
                digest = hashlib.sha256(given.read_bytes()).hexdigest()
                meta[f"input-sha256:{given.name}"] = digest
            for command in commands:
                script = scripts / shlex.split(command)[0]
                digest = hashlib.sha256(script.read_bytes()).hexdigest()
                meta[f"sha256:{script.name}"] = digest
            connection.executemany("INSERT INTO meta VALUES (?, ?)", meta.items())
            given_names = {given.name for given in inputs}
            for produced in sorted(work.glob("*.csv")):
                if produced.name in given_names:
                    continue
                count = store_table(connection, produced.stem, produced)
                line = f"table {produced.stem}: {count} rows"
                other = None if reference is None else reference / produced.name
                if other is not None and other.is_file():
                    same = load_csv(produced) == load_csv(other)
                    line += (
                        ", equals the reference CSV"
                        if same
                        else ", DIFFERS from the reference CSV"
                    )
                report.append(line)
        connection.close()
    return report


################################################################
def main(argv: list[str] | None = None) -> int:
    """Parse the command line, run, and print the report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scripts", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--reference", type=Path)
    parser.add_argument(
        "--input",
        type=Path,
        action="append",
        default=[],
        help="a file the commands read; copied next to the scripts",
    )
    parser.add_argument("commands", nargs="+")
    arguments = parser.parse_args(argv)
    for line in run(
        arguments.scripts,
        arguments.commands,
        arguments.output,
        arguments.reference,
        arguments.input,
    ):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
