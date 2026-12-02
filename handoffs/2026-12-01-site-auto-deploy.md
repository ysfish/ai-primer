---
status: open
created: 2026-12-01
repo: ysfish/ai-primer
---

# Handoff: turn on auto-deploy for the primer website

## Goal

The website should rebuild by itself every time `main` changes. Right now it doesn't:
each change needs a manual deploy in DigitalOcean.

The cause: the live App Platform app (named `ai-primer`) uses a plain **Git** source,
the repo's public clone link, instead of a **GitHub** source. App Platform only deploys
on push from a GitHub source, through DigitalOcean's GitHub app. The app's build
settings are otherwise right: `zensical build --strict`, output `site`, source `/`,
branch `main`.

Done so far: the merge of pull request #2 (commit `7180895`) was deployed by hand on
2026-12-01, by updating the app with its own spec plus `update_all_source_versions`.
That's also the way to kick over a deploy again until this is fixed.

## Read first, in order

1. `WEBSITE.md`, "Publishing it on DigitalOcean" and "When something doesn't work".
2. `.do/app.yaml`, the intended spec, which already uses a `github:` source with
   `deploy_on_push: true`.

## Next step

The owner checks GitHub → Settings → Applications → DigitalOcean → Configure, and makes
sure `ysfish/ai-primer` is among the repos it can see (add it if not).

## After that

1. Change the live app's static site source from `git:` (`repo_clone_url`) to
   `github:` with `repo: ysfish/ai-primer`, `branch: main`, `deploy_on_push: true`.
   Keep every other setting as it is. This is a settings change, so confirm with the
   owner first.
2. Push a small doc-only change to `main` (or wait for the next real one) and check a
   deploy starts on its own and finishes `ACTIVE` on that commit.
3. Set this note's status to `done`.

## Open questions

- None, beyond the owner doing the GitHub app step above.
