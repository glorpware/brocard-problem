This project belongs to the workspace in `~/workspace`. Read `~/workspace/AGENTS.md` first, and follow it.

Read `~/workspace/rules/mathematics.md`.

This project investigates the Brocard–Ramanujan conjecture, that n! + 1 = m² has no solutions beyond n = 4, 5, 7. Its first content is a conversion of the saved ChatGPT research conversation (`../data/chatgpt-share-6b15afc8/`) into this repository's index, branch files, scripts and Lean project. A converted claim keeps a pointer to where it appeared and gets only the status it earns here; appearing in the conversation earns none. The conjecture's Lean statement comes from Formal Conjectures, not a new definition.

For research runs: write and record the mathematical evidence and Lean proof source before
committing and pushing the research branch. Build and audit with the pinned toolchain
before promoting any claim to `formalized`. If build access is unavailable, explicitly
record that blocker, keep proof attempts at `draft`/`heuristic`, and do not claim a
successful verification. Preserve `main` unless the owner explicitly requests a merge.
