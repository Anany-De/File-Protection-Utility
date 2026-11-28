import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from cryptography.fernet import InvalidToken
from file_protection import generate_key, transform


class ProtectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.key = self.root / 'key'
        self.source = self.root / 'original'
        self.encrypted = self.root / 'encrypted'
        self.restored = self.root / 'restored'
        generate_key(self.key)
        self.source.write_bytes(b'Confidential data\x00\xff')
        transform(self.source, self.encrypted, self.key)

    def test_round_trip(self):
        transform(self.encrypted, self.restored, self.key, True)
        self.assertEqual(self.source.read_bytes(), self.restored.read_bytes())
        self.assertNotEqual(self.source.read_bytes(), self.encrypted.read_bytes())

    def test_wrong_key(self):
        other = self.root / 'other'
        generate_key(other)
        with self.assertRaises(InvalidToken):
            transform(self.encrypted, self.restored, other, True)
        self.assertFalse(self.restored.exists())

    def test_tampering(self):
        self.encrypted.write_bytes(b'corrupted')
        with self.assertRaises(InvalidToken):
            transform(self.encrypted, self.restored, self.key, True)

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            transform(self.source, self.encrypted, self.key)
        with self.assertRaises(FileExistsError):
            generate_key(self.key)

    def test_empty_file(self):
        empty = self.root / 'empty'
        empty.touch()
        transform(empty, self.restored, self.key)
        output = self.root / 'empty-restored'
        transform(self.restored, output, self.key, True)
        self.assertEqual(output.read_bytes(), b'')


if __name__ == '__main__':
    unittest.main()
