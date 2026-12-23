# wary

Wary - Dependency Monitoring and Testing Tool.

Monitor Python package dependencies, detect version changes, automatically
trigger tests in dependent packages, and maintain a ledger of test results.

Phases:

- Phase 1: Core functionality (CLI, local storage)
- Phase 2: CI Integration (GitHub Actions)
- Phase 3: Community Tool (API + Web UI)

### Functions

| [`build_graph_from_librariesio`](#wary.build_graph_from_librariesio)(package_name, ...)   | Build dependency graph using Libraries.io API.   |
|----------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`build_graph_from_pipdeptree`](#wary.build_graph_from_pipdeptree)([packages])           | Build local dependency graph using pipdeptree.   |
| [`load_config`](#wary.load_config)([config_path])                        | Load configuration from YAML file.               |
| [`save_config`](#wary.save_config)(config[, config_path])                | Save configuration to YAML file.                 |
| [`get_package_info`](#wary.get_package_info)(package_name)                    | Get package information from PyPI.               |
| [`format_test_result`](#wary.format_test_result)(result)                        | Format a test result for display.                |

### Classes

| [`PackageVersion`](#wary.PackageVersion)                             | Represents a package at a specific version.          |
|---------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`DependencyEdge`](#wary.DependencyEdge)                             | An edge in the dependency graph.                     |
| [`TestResult`](#wary.TestResult)                                 | Result of running tests for a dependent package.     |
| [`DependencyGraph`](#wary.DependencyGraph)([store_path])              | Store dependency edges with upstream package as key. |
| [`VersionWatcher`](#wary.VersionWatcher)([store_path])               | Watch packages for new releases.                     |
| [`TestOrchestrator`](#wary.TestOrchestrator)([results_ledger])         | Orchestrate test runs for dependent packages.        |
| [`ResultsLedger`](#wary.ResultsLedger)([store_path])                | Store test results with test_id as key.              |
| [`PostgresDependencyGraph`](#wary.PostgresDependencyGraph)(connection_string) | Dependency graph backed by PostgreSQL.               |
| [`PostgresResultsLedger`](#wary.PostgresResultsLedger)(connection_string)   | Test results backed by PostgreSQL.                   |

### *class* wary.DependencyEdge

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

An edge in the dependency graph.

### *class* wary.DependencyGraph(store_path=None)

Bases: [`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping)

Store dependency edges with upstream package as key.

Uses dol for storage abstraction - can back with JSON files,
SQLite, or remote storage.

Key: upstream_package_name (str)
Value: List of DependencyEdge dicts

#### get_all_edges()

Flatten all edges.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](wary.base.html.md#wary.base.DependencyEdge)]

#### get_dependents(upstream)

Get all packages that depend on upstream.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](wary.base.html.md#wary.base.DependencyEdge)]

#### register_dependent(upstream, downstream, constraint='', test_command='pytest', contact='', \*\*metadata)

Register a new dependent package.

### *class* wary.PackageVersion

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

Represents a package at a specific version.

### *class* wary.PostgresDependencyGraph(connection_string)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Dependency graph backed by PostgreSQL.

Uses the same interface as DependencyGraph but stores data in PostgreSQL.

#### get_all_edges()

Get all dependency edges.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

#### get_dependents(upstream)

Get all packages that depend on upstream.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

#### register_dependent(upstream, downstream, constraint='', \*\*metadata)

Register a new dependent package.

### *class* wary.PostgresResultsLedger(connection_string)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Test results backed by PostgreSQL.

#### add_result(result)

Add a test result.

#### query_results(upstream_package=None, downstream_package=None, status=None, limit=1000)

Query results with filters.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### *class* wary.ResultsLedger(store_path=None)

Bases: [`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping)

Store test results with test_id as key.

Uses dol for storage abstraction.

#### add_result(result)

Add a test result.

#### get_latest_result(upstream_package, downstream_package)

Get most recent result for package pair.

* **Return type:**
  [`TestResult`](wary.base.html.md#wary.base.TestResult) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### query_results(upstream_package=None, downstream_package=None, status=None, after=None)

Query results with filters.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](wary.base.html.md#wary.base.TestResult)]

### *class* wary.TestOrchestrator(results_ledger=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Orchestrate test runs for dependent packages.

Creates isolated virtual environments, installs packages,
runs tests, captures results.

#### run_test(upstream_package, upstream_version, downstream_package, test_command='pytest', python_version='python3', timeout=600)

Run tests for a dependent package.

Steps:

1. Create temporary venv
2. Install upstream package at specified version
3. Install/clone downstream package
4. Run test command
5. Capture results
6. Cleanup

* **Return type:**
  [`TestResult`](wary.base.html.md#wary.base.TestResult)

#### test_all_dependents(upstream_package, upstream_version, graph)

Test all registered dependents of a package.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](wary.base.html.md#wary.base.TestResult)]

### *class* wary.TestResult

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

Result of running tests for a dependent package.

### *class* wary.VersionWatcher(store_path=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Watch packages for new releases.

Stores last-seen versions using dol.

#### check_for_updates(packages, callback=None)

Check packages for updates.

Returns dict of {package: (old_version, new_version)}
for packages with updates.

Callback is called with (package, old_ver, new_ver).

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]

#### get_latest_version(package)

Fetch latest version from PyPI.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### get_stored_version(package)

Get last-seen version from storage.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### update_stored_version(package, version)

Store version.

#### watch_continuously(packages, callback, interval=300)

Continuously poll for updates.

Use for local daemon mode.

### wary.build_graph_from_librariesio(package_name, api_key, depth=1)

Build dependency graph using Libraries.io API.

Docs: [https://libraries.io/api](https://libraries.io/api)

* **Return type:**
  [`DependencyGraph`](wary.graph.html.md#wary.graph.DependencyGraph)

### wary.build_graph_from_pipdeptree(packages=None)

Build local dependency graph using pipdeptree.

This gives you dependencies of installed packages,
but we need to invert it for reverse dependencies.

* **Return type:**
  [`DependencyGraph`](wary.graph.html.md#wary.graph.DependencyGraph)

### wary.format_test_result(result)

Format a test result for display.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### wary.get_package_info(package_name)

Get package information from PyPI.

Returns dict with keys: name, version, summary, home_page, etc.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]

### wary.load_config(config_path=None)

Load configuration from YAML file.

If config_path is None, looks for .wary.yml in current directory
or home directory.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

### wary.save_config(config, config_path=None)

Save configuration to YAML file.

### Modules

| [`base`](wary.base.html.md#module-wary.base)                 | Core data structures for wary dependency monitoring.   |
|----------------------------------------------------------------------------------------|--------------------------------------------------------|
| [`cli`](wary.cli.html.md#module-wary.cli)                   | Command-line interface for wary.                       |
| [`graph`](wary.graph.html.md#module-wary.graph)               | Dependency graph management for wary.                  |
| [`ledger`](wary.ledger.html.md#module-wary.ledger)             | Test results ledger for wary.                          |
| [`my_qh`](wary.my_qh.html.md#module-wary.my_qh)               | Extensions to qh for features we wish existed.         |
| [`my_uf`](wary.my_uf.html.md#module-wary.my_uf)               | Extensions to uf for features we wish existed.         |
| [`orchestrator`](wary.orchestrator.html.md#module-wary.orchestrator) | Test orchestration for wary.                           |
| [`stores`](wary.stores.html.md#module-wary.stores)             | Alternative storage backends for wary.                 |
| [`util`](wary.util.html.md#module-wary.util)                 | Utility functions for wary.                            |
| [`watcher`](wary.watcher.html.md#module-wary.watcher)           | Version watching and monitoring for wary.              |
