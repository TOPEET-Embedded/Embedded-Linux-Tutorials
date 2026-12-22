"""Read-only companion to the public 2026-12-22 TOPEET EP02 lesson.
No devices are opened; no driver, register, or network settings are changed.
"""
from pathlib import Path
import argparse


def list_names(path):
    try:
        return sorted(p.name for p in path.iterdir())
    except (FileNotFoundError, NotADirectoryError, PermissionError):
        return None


def inspect(root=Path('/')):
    root = Path(root)
    return {
        'null_is_character_device': (root / 'dev/null').is_char_device(),
        'block_names': list_names(root / 'sys/class/block'),
        'network_names': list_names(root / 'sys/class/net'),
        'input_names': list_names(root / 'dev/input'),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='/', type=Path, help='Root directory; can be a fixture for practice')
    args = parser.parse_args()
    for key, value in inspect(args.root).items():
        if value is None:
            print(f'{key}: unavailable')
        elif isinstance(value, list):
            print(f'{key}: {", ".join(value) if value else "(empty)"}')
        else:
            print(f'{key}: {value}')


if __name__ == '__main__':
    main()
