# proofline ci review on workflow_run

A minimal reproduction for `proofline ci review` on a `workflow_run` event.

- `Tests` runs on `pull_request`. A fork's run of it can't hold a Proofline secret or get `id-token: write`.
- `Proofline` runs on `workflow_run` after `Tests` and calls `proofline ci review` twice:
  - **released**: CLI 0.26.6, the latest release. It reads the commit from `GITHUB_SHA`, which on this event is the default branch's head, so it waits for a review that never exists and exits 4 when `--timeout` runs out.
  - **patched**: the CLI built from the fix branch. It reads `workflow_run.head_sha`, which is the pull request's head that Proofline reviewed.

Both jobs sign in with the `PROOFLINE_TOKEN` and `PROOFLINE_ORGANIZATION_ID` repository secrets when they are set, and with GitHub OIDC otherwise. How the CLI signs in doesn't change which commit it waits for.
