# rupert_config

`RupertConfig` loads a UTF-8 JSON object into a Python dictionary. It does not
require Kafka or the Rupert logger.

## Installation

Python 3.10 or later is required. Install from this checkout:

```bash
python -m pip install -e .
```

The package depends on `beartype`.

## Configuration file

The file must contain a JSON **object** at the top level. Its keys and nested
values are application-defined; this package does not impose a schema or
provide defaults. For example:

```json
{
  "service": {
    "host": "127.0.0.1",
    "port": 8000
  },
  "logging": {
    "log_directory": "./logs",
    "level": "INFO",
    "rotation": "10 MB",
    "retention": "7 days"
  }
}
```

The `logging` object above is an example for
[rupert_logger](https://github.com/mymadlab/rupert_logger); `RupertConfig`
does not validate or interpret it.

## Loading and reloading

```python
from rupert_config import RupertConfig

settings = RupertConfig("./settings.json")
host = settings.config["service"]["host"]

# Read the configured file again, replacing the in-memory dictionary.
settings.reload()

# Read another file without changing settings.config or settings.config_file.
other_settings = settings.load("./other-settings.json")
```

| API | Behavior |
| --- | --- |
| `RupertConfig(config_file: str)` | Stores the path in `config_file` and immediately loads it into `config`. |
| `config` | The current mutable dictionary. Changes affect memory only; they are not saved to the file. |
| `config_file` | The path used by `reload()`. It can be changed to another string before calling `reload()`. |
| `load(config_file: str) -> dict` | Reads and returns the specified file without updating the instance's stored path or configuration. |
| `reload() -> None` | Reads `config_file` again and replaces `config` only after a successful load. It does not merge dictionaries. |

Paths are passed directly to Python's `open()`: use a string, and expand `~`
or environment variables yourself if needed. Relative paths are resolved
against the working directory at each load or reload, not at construction.
This package does not write files, encrypt values, interpolate variables, or
automatically reload changes.

## Errors and sensitive data

Errors propagate to the caller. Common cases include `FileNotFoundError` or
`PermissionError` for file access, `UnicodeDecodeError` for invalid UTF-8,
and `json.JSONDecodeError` for malformed JSON. A non-object JSON root or an
argument of the wrong type is rejected by `beartype`; for example, an array
root raises `beartype.roar.BeartypeCallHintReturnViolation`.

If `reload()` fails, the previous `config` dictionary remains available. The
file path remains whatever is currently stored in `config_file`.

JSON files are plaintext. Restrict access to configuration files containing
credentials and avoid logging the loaded dictionary.

## Tests

```bash
python -m pip install -e '.[test]'
python -m behave
```
