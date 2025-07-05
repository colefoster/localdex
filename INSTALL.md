# LocalDex Installation Guide

This guide explains how to install and set up LocalDex for your project.

## Quick Installation

### Using pip (Recommended)

```bash
# Basic installation
pip install localdex

# With specific data sets
pip install localdex[gen1]  # Generation 1 only
pip install localdex[full]  # All data sets
```

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/localdex.git
cd localdex

# Install in development mode
pip install -e .

# Or install with specific extras
pip install -e .[dev,full]
```

## Data Setup

LocalDex comes with sample data, but you can download additional data using the included downloader:

```bash
# Download all Pokemon data
python -m localdex.download_data --pokemon-only

# Download with limits
python -m localdex.download_data --pokemon-limit 151 --move-limit 100

# Download to custom directory
python -m localdex.download_data --output ./my_pokemon_data
```

## Basic Usage

```python
from localdex import LocalDex

# Initialize
dex = LocalDex()

# Get Pokemon
pikachu = dex.get_pokemon("pikachu")
print(f"{pikachu.name} - {pikachu.types}")

# Get moves
thunderbolt = dex.get_move("thunderbolt")
print(f"{thunderbolt.name} - Power: {thunderbolt.base_power}")

# Search Pokemon
fire_types = dex.search_pokemon(type="Fire")
print(f"Found {len(fire_types)} Fire type Pokemon")
```

## Command Line Interface

LocalDex includes a CLI for quick data access:

```bash
# Get Pokemon information
localdex pokemon pikachu

# Search Pokemon
localdex search --type Fire --generation 1

# Get move information
localdex move thunderbolt

# List all Pokemon
localdex list-pokemon --limit 10

# Export data
localdex export --type pokemon --format json --output pokemon.json
```

## Data Structure

LocalDex expects data in the following structure:

```
localdex/
├── data/
│   ├── pokemon/
│   │   ├── pikachu.json
│   │   ├── charizard.json
│   │   └── ...
│   ├── moves/
│   │   ├── thunderbolt.json
│   │   ├── fire-blast.json
│   │   └── ...
│   ├── abilities/
│   │   ├── static.json
│   │   ├── blaze.json
│   │   └── ...
│   └── items/
│       ├── thunder-stone.json
│       ├── fire-stone.json
│       └── ...
```

## Custom Data Path

You can specify a custom data path when initializing LocalDex:

```python
from localdex import LocalDex

# Use custom data directory
dex = LocalDex(data_path="/path/to/your/pokemon/data")

# Or use relative path
dex = LocalDex(data_path="./my_pokemon_data")
```

## Performance Optimization

LocalDex includes several performance features:

- **Caching**: Data is cached in memory for faster access
- **Indexing**: Pre-built indexes for common search patterns
- **Lazy Loading**: Data is loaded on-demand

```python
# Disable caching for memory-constrained environments
dex = LocalDex(enable_caching=False)

# Check cache statistics
stats = dex.get_cache_stats()
print(f"Cached Pokemon: {stats['pokemon_by_name']}")
```

## Troubleshooting

### Common Issues

1. **Data not found**: Ensure your data directory contains the expected JSON files
2. **Import errors**: Make sure you have the required dependencies installed
3. **Memory issues**: Consider disabling caching or using data limits

### Getting Help

- Check the [README.md](README.md) for detailed documentation
- Review the [examples](examples/) directory for usage examples
- Open an issue on GitHub for bugs or feature requests

## Development Setup

For contributors:

```bash
# Clone and setup development environment
git clone https://github.com/yourusername/localdex.git
cd localdex
pip install -e .[dev]

# Run tests
pytest

# Format code
black .
isort .

# Type checking
mypy .

# Linting
flake8 .
```

## License

LocalDex is licensed under the MIT License. See [LICENSE](LICENSE) for details. 