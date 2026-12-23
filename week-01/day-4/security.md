
# Security Notes

## Why deleting a secret is not enough

When a secret is committed to Git, it becomes part of
the repository history.

Deleting the secret from the current file does not
remove it from previous commits.

Anyone with access to the repository history may
still find the old secret.

## How to protect secrets

- Never commit the `.env` file.
- Add `.env` to `.gitignore`.
- Use `config.example.env` as a safe template.
- Keep real API keys and passwords private.

## If a secret is exposed

1. Revoke the exposed secret.
2. Generate a new credential.
3. Check repository history.
4. Make sure the new credential is stored safely.

