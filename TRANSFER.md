# Moving the project to another machine

## What this repository contains

This is a curated checkpoint (about 13 MB before Git metadata). It contains:

- the authoritative status, open problems and retraction list;
- the two canonical explicit witnesses;
- exact, runnable verification scripts for both witnesses;
- the exact scalar certificate code/data for the small-prime and staircase claims;
- selected proofs and audit reports;
- selected frontier code for continued research.

It intentionally does **not** contain the 1.7 GB `.oma/scratch/n7-r1` tree or all 158 historical top-level reports from the original workspace. Those remain at their original location on the author's machine and should be archived separately if a complete forensic record is wanted.

## Published remote

The curated checkpoint is published at:

<https://github.com/gwr0-0/squarefree-covering-multiplicity>

The remote was created by the user and its visibility at publication was **public**. Default branch: `main`. No license has been selected. The commit author uses GitHub's noreply address rather than a personal email.

## Updating the published repository

For later checkpoints, after the user approves the changes:

```sh
git add .
python3 scripts/update_manifest.py
python3 scripts/verify_core.py
git commit -m "Describe the new checkpoint"
git push
```

## Fresh clone on another machine

```sh
git clone https://github.com/gwr0-0/squarefree-covering-multiplicity.git
cd squarefree-covering-multiplicity
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/verify_core.py
```

If transferring without GitHub access, copy the whole directory (for example with `rsync -a` or a tar archive) and run the same verification commands.

## Starting the new session

Open the new agent session with this repository as the working directory and paste the contents of `NEW_SESSION_PROMPT.md`. The new session should read `START_HERE.md` before doing research. Do not rely on the old conversation being available.

## Raw archive (optional, local only)

The old workspace's raw files are useful for forensic recovery but are too large for ordinary Git. A possible archive command, run on the original machine only after checking the destination path, is:

```sh
tar -C /Users/gwr0-0/GitHub/open-math-agents \
  -czf /path/to/erdos7-raw-2026-12-24.tar.gz \
  erdos7-*.md .oma/scratch/n7-r1
```

Then record `shasum -a 256 /path/to/erdos7-raw-2026-12-24.tar.gz` and store the archive on an external drive or private storage. This archive is not needed to verify the curated checkpoint. Some original scripts contain absolute paths or machine-specific compiled libraries; discard `__pycache__` and local virtual environments when transferring the raw tree.

## Files deliberately left behind

- solver logs and large `.npz`/`.npy` intermediates;
- generated search logs and outdated intermediate families;
- machine-specific `pylibs/` compiled extensions;
- the exhaustive chronological session log and all superseded reports.

The curated copies are a starting point, not a replacement for the raw archive if an audit requires the exact original solver transcript.
