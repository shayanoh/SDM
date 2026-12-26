---
name: release
description: Use when asked to release SDM, cut or publish a new version, tag a release, bump the version for a release, or when the Release workflow failed.
---

# Releasing SDM

A pushed tag `v<version>` runs `.github/workflows/release.yml`: universal DMG,
Windows installer, Linux deb, rpm and AppImage, published as a GitHub release
with that version's `CHANGELOG.md` section as the notes.

## Steps

1. Start on `main`, clean and level with `origin/main`. `git fetch --tags`.
2. Pick the version. If the user did not say patch, minor or major, ask.
3. Complete the notes. Compare `git log <last tag>..HEAD` with `[Unreleased]` in
   `CHANGELOG.md` and add what users would notice (Added, Changed, Fixed,
   Removed). Rename the section to `## [x.y.z] - YYYY-MM-DD` and add an empty
   `## [Unreleased]` above it.
4. `python3 scripts/version.py x.y.z`, then check the notes with
   `python3 scripts/release_notes.py x.y.z`.
5. If dependencies changed, run `python3 scripts/generate_licenses.py`.
6. Commit as `Release x.y.z` and push `main`.
7. **Wait for CI to pass on that commit.** The Release workflow does not check it.
   Pushing again cancels the running CI.
8. `git tag vx.y.z && git push origin vx.y.z`
9. Follow the run to the end, then confirm the release has all five files, each
   with the version in its name: `gh release view vx.y.z`.
10. Tell the user the release URL and anything that was not tested.

## Waiting and reading `gh`

- Runs take about 15 to 25 minutes. Wait with one background command that loops
  until `gh run view <id> --json status` says `completed`; do not poll by hand.
- `gh run watch` once exited with an error on a run that succeeded. Read the
  run's `conclusion` before believing a failure.
- The `rtk` hook cuts `gh` output short. Use `rtk proxy gh ...`.

## When it fails

| Problem | What to do |
|---|---|
| Workflow, packaging or Tauri config changed since the last release | Before tagging, run `gh workflow run release.yml --ref main`. It builds everything and publishes nothing. |
| Network or runner fault | `gh run rerun <id> --failed` |
| Bug in the code or workflow after tagging | Fix it on `main`, then release the next patch version. Moving or deleting a pushed tag needs the user's explicit OK. |
| "tag does not match version" | The tag is on the wrong commit or step 4 was skipped. |
