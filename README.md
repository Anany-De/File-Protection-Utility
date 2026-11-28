# File Protection Utility
Encrypt and restore individual files with Fernet authenticated encryption.

## Setup
Use Python 3.9+ and run `python -m pip install -r requirements.txt` then `python file_protection.py`.

## Example
Choose 1 and create `secret.key`. Choose 2, enter `notes.txt`, `notes.txt.enc`, and `secret.key`. Choose 3, enter `notes.txt.enc`, `restored.txt`, and `secret.key`. Output paths must not exist. Choose 4 to exit.

## Security
Keep the key private and backed up separately; anyone with it can decrypt the file. Never commit keys or private data. Original files remain unchanged and readable. This is not full disk encryption or an access control system. Files are loaded entirely into memory, so this utility is intended for small and medium files. File names are not encrypted. On Windows, use filesystem permissions to restrict key access.

## Tests
Run `python -m unittest -v`. GitHub Actions configuration is included.
