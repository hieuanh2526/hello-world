# Source

This skill is copied from [alstonlo/camera-ready](https://github.com/alstonlo/camera-ready)
(version 0.3.0, commit `e621df7`), by Alston Lo.

Licensed under the MIT License (see `LICENSE`). Only the skill folder
(`SKILL.md`, `references/` and `agents/`) is included; the plugin manifests,
guide generator script and tests stay in the upstream repository.

## Changes from upstream

None. The files are unchanged, so `references/guide.md` can be refreshed from
upstream by copying `skills/camera-ready/` again.

## Usage

`/camera-ready [lite|full] <request>`, for example `/camera-ready polish §3` or
`/camera-ready full cut this to eight pages`. The skill only runs when named
(`disable-model-invocation: true`).
