# Upload to the portfolio

1. Extract the ZIP and locate the project-7-azure-enterprise-sso folder.
2. The screenshots/ folder already contains 28 sanitized images. Review them before publishing; never add original private evidence.
3. In your local Cloud-IAM-Security-LAB clone, copy this entire folder alongside project-6-azure-identity-lifecycle-management.
4. Inspect its files and check that no sensitive information or files are present.
5. Commit only this folder from the repo root:

```bash
git status
git add project-7-azure-enterprise-sso/
git diff --cached --stat
git diff --cached --name-only
git commit -m "Add Project 7 Microsoft Entra enterprise SSO lab"
git push
```

Review any already staged changes before committing. Alternatively, use GitHub's Add file > Upload files on the repository root and drag the extracted project folder (not the ZIP), check the preview and commit.

Suggested root README entry:

```markdown
- [Project 7 — Microsoft Entra Enterprise SSO & Authentication Management](project-7-azure-enterprise-sso/README.md) — SAML federation, application assignments, authentication troubleshooting, and sign-in/audit log validation.
```

Verify README rendering and links on GitHub. This package has not been published to your repository.
