# Upload to the existing portfolio

1. Extract the ZIP on your Mac. Keep the enclosing `project-6-azure-identity-lifecycle-management` folder intact.
2. Review the screenshots and sample reports before making them public. The original two Mac CSV exports can replace the reconstructed files after privacy inspection; update report provenance if you do so.
3. Open your existing Cloud-IAM-Security-LAB GitHub repository. Use **Add file → Upload files** from the repository root.
4. Drag the extracted project folder into the upload area. Confirm GitHub shows files under the project folder (not scattered in the root). If the browser does not preserve the enclosing folder, use a local Git checkout instead.
5. Commit with the message: `Add Microsoft Entra ID identity lifecycle management lab`.
6. Verify the project README renders, the screenshots open, and all linked files work. Add a link to the new project from the portfolio's existing root README; do not replace the existing root README.
7. Keep local files containing credentials or live reports out of the public repository.

## Alternative: local Git

From the root of a local clone of your portfolio, copy the whole extracted folder into that clone. Then run:

```bash
git status
git add project-6-azure-identity-lifecycle-management/
git diff --cached --stat
git commit -m "Add Microsoft Entra ID identity lifecycle management lab"
git push
```

Review exactly what is staged before committing. These commands do not replace existing project files.
