from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
import os


def generate_key(path):
    key = Fernet.generate_key()
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'wb') as file:
        file.write(key)


def transform(source, destination, key_path, decrypt=False):
    cipher = Fernet(Path(key_path).read_bytes())
    data = Path(source).read_bytes()
    result = cipher.decrypt(data) if decrypt else cipher.encrypt(data)
    with Path(destination).open('xb') as file:
        file.write(result)


def main():
    while True:
        print('\n1. Generate key\n2. Encrypt file\n3. Decrypt file\n4. Exit')
        choice = input('Choice: ').strip()
        if choice == '4':
            break
        try:
            if choice == '1':
                generate_key(input('New key path: '))
                print('Key generated successfully.')
            elif choice in ('2', '3'):
                source = input('Input file: ')
                destination = input('New output file: ')
                key = input('Key file: ')
                transform(source, destination, key, decrypt=choice == '3')
                print('File restored successfully.' if choice == '3' else 'File encrypted successfully.')
            else:
                print('Invalid choice.')
        except InvalidToken:
            print('Error: incorrect key or damaged encrypted file.')
        except (OSError, ValueError) as error:
            print(f'Error: {error}')


if __name__ == '__main__':
    main()
