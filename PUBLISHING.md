# Publishing the prepared source tree

Suggested repository name: **fibonacci-run-degree-audit**.

Suggested description:

> Exact-arithmetic audit and normalization note for Conjecture 6.7 of Eğecioğlu and Iršič (2021). AI-assisted; novelty not established.

The user authorized public publication. At preparation time, the connected
GitHub tool could read and write existing repositories but did not expose
repository creation. The local `gh` client had no authenticated session;
the browser's creation page required sign-in. No remote repository was
created by this workflow, and hosted CI was not executed.

The source archive contains the complete files, including `.github/workflows`.
The companion Git bundle preserves the prepared initial commit and can be
cloned offline. A Python virtual environment, downloaded copyrighted papers,
secrets and unrelated workspace files are not included.

## Publish from the archive

Extract the archive and run the commands in README.md to check it locally.
In an authenticated GitHub CLI session, from the extracted source directory:

```bash
git init -b main
git add .
git commit -m "Add exact Fibonacci-run degree normalization audit"
gh repo create masomo88/fibonacci-run-degree-audit --public --source . --remote origin --push --description "Exact-arithmetic audit and normalization note for Conjecture 6.7 of Egecioglu and Irsic (2021). AI-assisted; novelty not established."
```

Git needs the publisher's normal configured author identity for the commit.
The target account `masomo88` is the login returned by the connected GitHub
profile. If using GitHub's website instead, create a public repository and
upload the source tree while preserving directories and `.github/workflows`.
Do not upload the ZIP or Git bundle as a substitute for the source tree.

After publication, verify the uploaded files and actual Actions results.
Update `data/validation.json` only to record actions that really occurred.
The presence of a configured workflow alone must not be described as passing CI.
