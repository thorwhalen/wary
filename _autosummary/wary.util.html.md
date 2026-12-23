# wary.util

Utility functions for wary.

### Functions

| [`format_test_result`](#wary.util.format_test_result)(result)           | Format a test result for display.                                    |
|---------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| [`get_package_info`](#wary.util.get_package_info)(package_name)       | Get package information from PyPI.                                   |
| [`load_config`](#wary.util.load_config)([config_path])           | Load configuration from YAML file.                                   |
| [`parse_version_constraint`](#wary.util.parse_version_constraint)(constraint) | Parse a version constraint like '>=1.0.0' into operator and version. |
| [`save_config`](#wary.util.save_config)(config[, config_path])   | Save configuration to YAML file.                                     |

### wary.util.format_test_result(result)

Format a test result for display.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### wary.util.get_package_info(package_name)

Get package information from PyPI.

Returns dict with keys: name, version, summary, home_page, etc.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### wary.util.load_config(config_path=None)

Load configuration from YAML file.

If config_path is None, looks for .wary.yml in current directory
or home directory.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

### wary.util.parse_version_constraint(constraint)

Parse a version constraint like ‘>=1.0.0’ into operator and version.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  (operator, version)

### wary.util.save_config(config, config_path=None)

Save configuration to YAML file.
