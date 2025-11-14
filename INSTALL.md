# Installation Guide

## Quick Installation

### Using Installation Scripts

#### Linux/macOS:
```bash
chmod +x install.sh
./install.sh
```

#### Windows:
```cmd
install.bat
```

### Manual Installation

#### 1. Create Virtual Environment (Recommended)

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

#### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 3. Install Package

**Development mode (recommended for development):**
```bash
pip install -e .
```

**Regular installation:**
```bash
pip install .
```

## Dependencies

The package requires the following dependencies:

- `cryptography>=41.0.0` - For encryption/decryption functionality
- `passlib[bcrypt]>=1.7.4` - For password hashing
- `python-dateutil>=2.8.2` - For datetime parsing

These are automatically installed when you install the package or run `pip install -r requirements.txt`.

## Development Dependencies

For development, you can install additional tools:

```bash
pip install -e ".[dev]"
```

This includes:
- `pytest>=7.0.0` - Testing framework
- `pytest-cov>=4.0.0` - Coverage plugin
- `black>=23.0.0` - Code formatter
- `flake8>=6.0.0` - Linter
- `mypy>=1.0.0` - Type checker

## Verification

After installation, verify the package is working:

```python
from fastapi_utils import generate_key, encrypt, decrypt

# Test encryption
key = generate_key()
encrypted = encrypt("test", key)
decrypted = decrypt(encrypted, key)
print(f"Decrypted: {decrypted}")  # Should print: "test"
```

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution:** Make sure the virtual environment is activated and the package is installed:
```bash
pip install -e .
```

### Issue: Import errors for dependencies
**Solution:** Install dependencies manually:
```bash
pip install -r requirements.txt
```

### Issue: Permission denied (Linux/macOS)
**Solution:** Use `python3` instead of `python`, or check Python installation:
```bash
python3 -m pip install -e .
```

