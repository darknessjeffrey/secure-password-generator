# secure-password-generator

## The problem
You need a strong password for a new account, but passwords you invent yourself are predictable, and reusing one everywhere is risky.

## What it does
Generates strong random passwords using the operating system's secure random source. You choose the length, how many to generate, and which character sets to include or exclude.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 secure-password-generator.py [--length N] [--count N] [--no-upper] [--no-digits] [--no-symbols] [--no-ambiguous]
```

## Examples
```bash
python3 secure-password-generator.py
python3 secure-password-generator.py --length 20 --count 3
python3 secure-password-generator.py --no-symbols --no-ambiguous
```

## Example output
```
k7$Qw!2xPz9#mR4v
```

## License
MIT
