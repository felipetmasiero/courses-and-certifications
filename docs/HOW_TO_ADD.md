# How to add a new credential

1. Create the skeleton:
   ```bash
   python scripts/new_credential.py "Issuer" "Course name" --type badge   # or certificate / diploma
   ```
2. Copy the files into the new folder in `credentials/`:
   - the badge image (PNG) and/or the certificate (**PDF preferred**, it is the original issued document)
   - optional: a screenshot of the official verification page
3. Edit `credential.json`: issue date, credential ID, **`verify_url`** (the official link) and skills.
4. Rebuild the README and hashes:
   ```bash
   python scripts/build.py
   ```
5. Commit and push (ideally with a signed commit, see below).

## Making a credential credible

A PNG alone proves nothing: anyone can make one. Stack as many of these as possible:

| Level | What to do | Why it helps |
|---|---|---|
| 1. Official verification link | Put the issuer's public URL (OpenAI Academy, Credly, Coursera, Google, Microsoft Learn…) in `verify_url` | The only thing a recruiter can check **on the issuer's own site** |
| 2. Credential ID | Fill `credential_id` when the issuer provides one | Lets anyone look it up |
| 3. Original file | Keep the PDF/PNG exactly as issued | Raw evidence |
| 4. SHA-256 hash | Generated automatically in `credentials/INDEX.json` | Proves the file was not edited after it was added |
| 5. Public profile | Add the credential to LinkedIn (“Licenses & certifications”) with the same URL/ID | Cross-checkable second source |
| 6. Signed commits | Enable commit signing (GPG/SSH) so GitHub shows **Verified** | Proves it was really this account that published it |
| 7. Issuer-hosted badge | Prefer platforms that issue [Open Badges](https://openbadges.org/) (Credly, Accredible, Badgr) | Badge is machine-verifiable and the PNG can embed the metadata |

Tip: when the issuer lets you “share” or “download” the credential, grab the **public share link**, not a screenshot of your dashboard.

## Signing commits (one-time setup, SSH)
```bash
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true
```
Then add the same public key on GitHub under *Settings → SSH and GPG keys → New SSH key → Key type: Signing key*.
