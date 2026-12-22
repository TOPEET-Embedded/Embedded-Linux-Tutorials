import tempfile
import unittest
from pathlib import Path
from inspect_interfaces import inspect

class TestInspectInterfaces(unittest.TestCase):
    def test_fixture_sort_and_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ['sys/class/block/sdb', 'sys/class/block/sda', 'sys/class/net/eth0', 'sys/class/net/lo']:
                (root / name).mkdir(parents=True)
            result = inspect(root)
            self.assertEqual(result['block_names'], ['sda', 'sdb'])
            self.assertEqual(result['network_names'], ['eth0', 'lo'])
            self.assertIsNone(result['input_names'])
            self.assertFalse(result['null_is_character_device'])
    def test_empty_not_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'dev/input').mkdir(parents=True)
            self.assertEqual(inspect(root)['input_names'], [])
    def test_host_null(self):
        if not Path('/dev/null').exists():
            self.skipTest('/dev/null unavailable')
        self.assertTrue(inspect()['null_is_character_device'])

if __name__ == '__main__':
    unittest.main()
