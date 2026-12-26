# Moving the project to another machine

## What this repository contains

This curated archive contains the following materials.

- the authoritative status, open problems and retraction list
- the two canonical explicit witnesses
- exact, runnable verification scripts for both witnesses
- the exact scalar certificate code/data for the small-prime and staircase claims
- the [research manuscripts](research/INDEX.md), selected reviews, corrections and replay scripts, including the [fourth counting draft](research/strong_blockers_revision4/README.md)
- selected frontier code for continued research.

It intentionally does **not** contain the 1.7 GB `.oma/scratch/n7-r1` tree or all 158 historical top-level reports from the original workspace. Those remain at their original location on the author's machine and should be archived separately if a complete forensic record is wanted.

## Published remote

The curated checkpoint is published at:

<https://github.com/gwr0-0/squarefree-covering-multiplicity>

The remote was created by the user and its visibility at publication was **public**. Default branch: `main`. No license has been selected. The commit author uses GitHub's noreply address rather than a personal email.

## Updating the published repository

Run the core verifier before editing. Preserve old versions and stage new files by explicit path after checking their contents. The manifest generator reads Git-tracked names and hashes their working-tree bytes. It ignores untracked scratch files. Ensure all intended changes are staged, including new files, before regenerating the manifest.

```sh
python3 scripts/update_manifest.py
git add MANIFEST.sha256
python3 scripts/update_manifest.py --check
python3 scripts/verify_core.py
python3 -B scripts/verify_research.py --all
git diff --cached --check
git diff --cached --stat
git status --short --branch
```

Check for unstaged edits before committing. Commit and push only with explicit authorization. Keep local reviews, caches, raw transcripts and unpublished drafts outside the staged files.

## Fresh clone on another machine

```sh
git clone https://github.com/gwr0-0/squarefree-covering-multiplicity.git
cd squarefree-covering-multiplicity
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/verify_core.py
python3 -B scripts/verify_research.py --counts
```

If transferring without GitHub access, export only the committed files with `git archive --format=tar HEAD > ../squarefree-covering-multiplicity.tar`. Unpack into an empty directory and run the same verification commands. The core and research verifiers work without Git metadata. Updating the manifest requires a Git checkout.

## Starting the new session

Open the new agent session with this repository as the working directory and paste the contents of `NEW_SESSION_PROMPT.md`. The new session should read `START_HERE.md` before doing research. Do not rely on the old conversation being available.

## Raw archive (optional, local only)

The original workspace and each checkout’s ignored `.work/` directory may contain unpublished drafts, external source trees and large intermediate files. Archive them separately on private storage if needed. Neither directory is required for the documented replays.

## Files deliberately left behind

- solver logs and large `.npz`/`.npy` intermediates
- generated search logs and outdated intermediate families
- machine-specific `pylibs/` compiled extensions
- the exhaustive chronological session log and all superseded reports.

An audit of an original solver transcript requires the raw archive.
