> built 2026-12-23 23:52 UTC from 37036d2 (main) · wary 0.0.4. Details: build_info.json

# index.html.md

# wary

Dependency Monitoring


# api.html.md

# API reference

| [`wary`](_autosummary/wary.html.md#module-wary)   | Wary - Dependency Monitoring and Testing Tool.   |
|---------------------------------------------------------------------|--------------------------------------------------|


# _autosummary/wary.html.md

# wary

Wary - Dependency Monitoring and Testing Tool.

Monitor Python package dependencies, detect version changes, automatically
trigger tests in dependent packages, and maintain a ledger of test results.

Phases:

- Phase 1: Core functionality (CLI, local storage)
- Phase 2: CI Integration (GitHub Actions)
- Phase 3: Community Tool (API + Web UI)

### Functions

| [`build_graph_from_librariesio`](_autosummary/wary.html.md#wary.build_graph_from_librariesio)(package_name, ...)   | Build dependency graph using Libraries.io API.   |
|----------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`build_graph_from_pipdeptree`](_autosummary/wary.html.md#wary.build_graph_from_pipdeptree)([packages])           | Build local dependency graph using pipdeptree.   |
| [`load_config`](_autosummary/wary.html.md#wary.load_config)([config_path])                        | Load configuration from YAML file.               |
| [`save_config`](_autosummary/wary.html.md#wary.save_config)(config[, config_path])                | Save configuration to YAML file.                 |
| [`get_package_info`](_autosummary/wary.html.md#wary.get_package_info)(package_name)                    | Get package information from PyPI.               |
| [`format_test_result`](_autosummary/wary.html.md#wary.format_test_result)(result)                        | Format a test result for display.                |

### Classes

| [`PackageVersion`](_autosummary/wary.html.md#wary.PackageVersion)                             | Represents a package at a specific version.          |
|---------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`DependencyEdge`](_autosummary/wary.html.md#wary.DependencyEdge)                             | An edge in the dependency graph.                     |
| [`TestResult`](_autosummary/wary.html.md#wary.TestResult)                                 | Result of running tests for a dependent package.     |
| [`DependencyGraph`](_autosummary/wary.html.md#wary.DependencyGraph)([store_path])              | Store dependency edges with upstream package as key. |
| [`VersionWatcher`](_autosummary/wary.html.md#wary.VersionWatcher)([store_path])               | Watch packages for new releases.                     |
| [`TestOrchestrator`](_autosummary/wary.html.md#wary.TestOrchestrator)([results_ledger])         | Orchestrate test runs for dependent packages.        |
| [`ResultsLedger`](_autosummary/wary.html.md#wary.ResultsLedger)([store_path])                | Store test results with test_id as key.              |
| [`PostgresDependencyGraph`](_autosummary/wary.html.md#wary.PostgresDependencyGraph)(connection_string) | Dependency graph backed by PostgreSQL.               |
| [`PostgresResultsLedger`](_autosummary/wary.html.md#wary.PostgresResultsLedger)(connection_string)   | Test results backed by PostgreSQL.                   |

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
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](_autosummary/wary.base.html.md#wary.base.DependencyEdge)]

#### get_dependents(upstream)

Get all packages that depend on upstream.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](_autosummary/wary.base.html.md#wary.base.DependencyEdge)]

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
  [`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### query_results(upstream_package=None, downstream_package=None, status=None, after=None)

Query results with filters.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)]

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
  [`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)

#### test_all_dependents(upstream_package, upstream_version, graph)

Test all registered dependents of a package.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)]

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
  [`DependencyGraph`](_autosummary/wary.graph.html.md#wary.graph.DependencyGraph)

### wary.build_graph_from_pipdeptree(packages=None)

Build local dependency graph using pipdeptree.

This gives you dependencies of installed packages,
but we need to invert it for reverse dependencies.

* **Return type:**
  [`DependencyGraph`](_autosummary/wary.graph.html.md#wary.graph.DependencyGraph)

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

| [`base`](_autosummary/wary.base.html.md#module-wary.base)                 | Core data structures for wary dependency monitoring.   |
|----------------------------------------------------------------------------------------|--------------------------------------------------------|
| [`cli`](_autosummary/wary.cli.html.md#module-wary.cli)                   | Command-line interface for wary.                       |
| [`graph`](_autosummary/wary.graph.html.md#module-wary.graph)               | Dependency graph management for wary.                  |
| [`ledger`](_autosummary/wary.ledger.html.md#module-wary.ledger)             | Test results ledger for wary.                          |
| [`my_qh`](_autosummary/wary.my_qh.html.md#module-wary.my_qh)               | Extensions to qh for features we wish existed.         |
| [`my_uf`](_autosummary/wary.my_uf.html.md#module-wary.my_uf)               | Extensions to uf for features we wish existed.         |
| [`orchestrator`](_autosummary/wary.orchestrator.html.md#module-wary.orchestrator) | Test orchestration for wary.                           |
| [`stores`](_autosummary/wary.stores.html.md#module-wary.stores)             | Alternative storage backends for wary.                 |
| [`util`](_autosummary/wary.util.html.md#module-wary.util)                 | Utility functions for wary.                            |
| [`watcher`](_autosummary/wary.watcher.html.md#module-wary.watcher)           | Version watching and monitoring for wary.              |


# _autosummary/wary.base.html.md

# wary.base

Core data structures for wary dependency monitoring.

### Classes

| [`DependencyEdge`](_autosummary/wary.base.html.md#wary.base.DependencyEdge)   | An edge in the dependency graph.                 |
|-------------------------------------------------------------------|--------------------------------------------------|
| [`PackageVersion`](_autosummary/wary.base.html.md#wary.base.PackageVersion)   | Represents a package at a specific version.      |
| [`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)       | Result of running tests for a dependent package. |

### *class* wary.base.DependencyEdge

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

An edge in the dependency graph.

### *class* wary.base.PackageVersion

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

Represents a package at a specific version.

### *class* wary.base.TestResult

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

Result of running tests for a dependent package.


# _autosummary/wary.cli.html.md

# wary.cli

Command-line interface for wary.


# _autosummary/wary.graph.html.md

# wary.graph

Dependency graph management for wary.

### Functions

| [`build_graph_from_librariesio`](_autosummary/wary.graph.html.md#wary.graph.build_graph_from_librariesio)(package_name, ...)   | Build dependency graph using Libraries.io API.   |
|----------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`build_graph_from_pipdeptree`](_autosummary/wary.graph.html.md#wary.graph.build_graph_from_pipdeptree)([packages])           | Build local dependency graph using pipdeptree.   |

### Classes

| [`DependencyGraph`](_autosummary/wary.graph.html.md#wary.graph.DependencyGraph)([store_path])   | Store dependency edges with upstream package as key.   |
|----------------------------------------------------------------------------------|--------------------------------------------------------|

### *class* wary.graph.DependencyGraph(store_path=None)

Bases: [`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping)

Store dependency edges with upstream package as key.

Uses dol for storage abstraction - can back with JSON files,
SQLite, or remote storage.

Key: upstream_package_name (str)
Value: List of DependencyEdge dicts

#### get_all_edges()

Flatten all edges.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](_autosummary/wary.base.html.md#wary.base.DependencyEdge)]

#### get_dependents(upstream)

Get all packages that depend on upstream.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](_autosummary/wary.base.html.md#wary.base.DependencyEdge)]

#### register_dependent(upstream, downstream, constraint='', test_command='pytest', contact='', \*\*metadata)

Register a new dependent package.

### wary.graph.build_graph_from_librariesio(package_name, api_key, depth=1)

Build dependency graph using Libraries.io API.

Docs: [https://libraries.io/api](https://libraries.io/api)

* **Return type:**
  [`DependencyGraph`](_autosummary/wary.graph.html.md#wary.graph.DependencyGraph)

### wary.graph.build_graph_from_pipdeptree(packages=None)

Build local dependency graph using pipdeptree.

This gives you dependencies of installed packages,
but we need to invert it for reverse dependencies.

* **Return type:**
  [`DependencyGraph`](_autosummary/wary.graph.html.md#wary.graph.DependencyGraph)


# _autosummary/wary.ledger.html.md

# wary.ledger

Test results ledger for wary.

### Classes

| [`ResultsLedger`](_autosummary/wary.ledger.html.md#wary.ledger.ResultsLedger)([store_path])   | Store test results with test_id as key.   |
|--------------------------------------------------------------------------------|-------------------------------------------|

### *class* wary.ledger.ResultsLedger(store_path=None)

Bases: [`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping)

Store test results with test_id as key.

Uses dol for storage abstraction.

#### add_result(result)

Add a test result.

#### get_latest_result(upstream_package, downstream_package)

Get most recent result for package pair.

* **Return type:**
  [`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### query_results(upstream_package=None, downstream_package=None, status=None, after=None)

Query results with filters.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)]


# _autosummary/wary.my_qh.html.md

# wary.my_qh

Extensions to qh for features we wish existed.

This module provides utilities for creating REST APIs that we’d like
to see in qh. These can be moved to qh later.

### Functions

| [`auto_api`](_autosummary/wary.my_qh.html.md#wary.my_qh.auto_api)(obj[, prefix])                       | Automatically create API endpoints from an object's methods.   |
|------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| [`create_flask_from_functions`](_autosummary/wary.my_qh.html.md#wary.my_qh.create_flask_from_functions)(functions[, ...]) | Create a Flask app from a dictionary of functions.             |
| [`json_api`](_autosummary/wary.my_qh.html.md#wary.my_qh.json_api)(func)                                | Decorator to make a function return JSON responses.            |
| [`require_auth`](_autosummary/wary.my_qh.html.md#wary.my_qh.require_auth)([api_key_header])                | Decorator to require API key authentication.                   |

### Classes

| [`SimpleAPI`](_autosummary/wary.my_qh.html.md#wary.my_qh.SimpleAPI)([title, version])   | A simple REST API builder.   |
|--------------------------------------------------------------------------------|------------------------------|

### *class* wary.my_qh.SimpleAPI(title='API', version='1.0.0')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A simple REST API builder.

This provides a Flask-like interface for building APIs quickly.
It’s what we wish qh had for simple use cases.

#### get_handler(path, method)

Get handler for a path and method.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]

#### route(path, methods=None)

Register a route.

### wary.my_qh.auto_api(obj, prefix='')

Automatically create API endpoints from an object’s methods.

This inspects an object and creates REST endpoints for its methods.

* **Parameters:**
  * **obj** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Object to create API from
  * **prefix** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – URL prefix for endpoints
* **Returns:**
  Dict of endpoint paths to handler functions

### wary.my_qh.create_flask_from_functions(functions, base_path='/api')

Create a Flask app from a dictionary of functions.

* **Parameters:**
  * **functions** ([`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)]) – Dict mapping endpoint paths to handler functions
  * **base_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Base path for all endpoints
* **Returns:**
  Flask app

### wary.my_qh.json_api(func)

Decorator to make a function return JSON responses.

Handles:

- Converting return values to JSON
- Setting correct content-type headers
- Error handling with JSON error responses

* **Return type:**
  [`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)

### wary.my_qh.require_auth(api_key_header='Authorization')

Decorator to require API key authentication.

* **Parameters:**
  **api_key_header** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Header name for API key (default: ‘Authorization’)

The decorator expects API keys to be validated against an
environment variable or config.


# _autosummary/wary.my_uf.html.md

# wary.my_uf

Extensions to uf for features we wish existed.

This module provides utilities for creating web UIs that we’d like
to see in uf. These can be moved to uf later.

### Functions

| [`make_badge`](_autosummary/wary.my_uf.html.md#wary.my_uf.make_badge)(text[, color])   | Helper to create a badge component.   |
|------------------------------------------------------------------------------|---------------------------------------|
| [`make_card`](_autosummary/wary.my_uf.html.md#wary.my_uf.make_card)(title, content)   | Helper to create a card component.    |
| [`make_stats`](_autosummary/wary.my_uf.html.md#wary.my_uf.make_stats)(stats)           | Helper to create a stats component.   |
| [`make_table`](_autosummary/wary.my_uf.html.md#wary.my_uf.make_table)(columns, rows)   | Helper to create a table component.   |

### Classes

| [`Component`](_autosummary/wary.my_uf.html.md#wary.my_uf.Component)(type, content[, props])   | Base UI component.          |
|--------------------------------------------------------------------------------------|-----------------------------|
| [`ComponentType`](_autosummary/wary.my_uf.html.md#wary.my_uf.ComponentType)(\*values)             | Types of UI components.     |
| [`Page`](_autosummary/wary.my_uf.html.md#wary.my_uf.Page)(title, components[, styles])   | A web page with components. |
| [`SimpleApp`](_autosummary/wary.my_uf.html.md#wary.my_uf.SimpleApp)([title])                  | A simple web app builder.   |

### *class* wary.my_uf.Component(type, content, props=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Base UI component.

#### to_html()

Convert component to HTML.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### *class* wary.my_uf.ComponentType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of UI components.

### *class* wary.my_uf.Page(title, components, styles=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A web page with components.

#### to_html()

Convert page to full HTML.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### *class* wary.my_uf.SimpleApp(title='App')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A simple web app builder.

#### get_page(path)

Get rendered HTML for a path.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### page(path, title=None)

Register a page route.

### wary.my_uf.make_badge(text, color='gray')

Helper to create a badge component.

* **Return type:**
  [`Component`](_autosummary/wary.my_uf.html.md#wary.my_uf.Component)

### wary.my_uf.make_card(title, content)

Helper to create a card component.

* **Return type:**
  [`Component`](_autosummary/wary.my_uf.html.md#wary.my_uf.Component)

### wary.my_uf.make_stats(stats)

Helper to create a stats component.

* **Return type:**
  [`Component`](_autosummary/wary.my_uf.html.md#wary.my_uf.Component)

### wary.my_uf.make_table(columns, rows)

Helper to create a table component.

* **Return type:**
  [`Component`](_autosummary/wary.my_uf.html.md#wary.my_uf.Component)


# _autosummary/wary.orchestrator.html.md

# wary.orchestrator

Test orchestration for wary.

### Classes

| [`TestOrchestrator`](_autosummary/wary.orchestrator.html.md#wary.orchestrator.TestOrchestrator)([results_ledger])   | Orchestrate test runs for dependent packages.   |
|---------------------------------------------------------------------------------------|-------------------------------------------------|

### *class* wary.orchestrator.TestOrchestrator(results_ledger=None)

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
  [`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)

#### test_all_dependents(upstream_package, upstream_version, graph)

Test all registered dependents of a package.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](_autosummary/wary.base.html.md#wary.base.TestResult)]


# _autosummary/wary.stores.html.md

# wary.stores

Alternative storage backends for wary.

This module provides PostgreSQL-based storage for production use.
The default file-based storage is fine for local/personal use, but
PostgreSQL is recommended for shared/production deployments.

### Classes

| [`PostgresDependencyGraph`](_autosummary/wary.stores.html.md#wary.stores.PostgresDependencyGraph)(connection_string)   | Dependency graph backed by PostgreSQL.   |
|-----------------------------------------------------------------------------------------------|------------------------------------------|
| [`PostgresResultsLedger`](_autosummary/wary.stores.html.md#wary.stores.PostgresResultsLedger)(connection_string)     | Test results backed by PostgreSQL.       |

### *class* wary.stores.PostgresDependencyGraph(connection_string)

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

### *class* wary.stores.PostgresResultsLedger(connection_string)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Test results backed by PostgreSQL.

#### add_result(result)

Add a test result.

#### query_results(upstream_package=None, downstream_package=None, status=None, limit=1000)

Query results with filters.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]


# _autosummary/wary.util.html.md

# wary.util

Utility functions for wary.

### Functions

| [`format_test_result`](_autosummary/wary.util.html.md#wary.util.format_test_result)(result)           | Format a test result for display.                                    |
|---------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| [`get_package_info`](_autosummary/wary.util.html.md#wary.util.get_package_info)(package_name)       | Get package information from PyPI.                                   |
| [`load_config`](_autosummary/wary.util.html.md#wary.util.load_config)([config_path])           | Load configuration from YAML file.                                   |
| [`parse_version_constraint`](_autosummary/wary.util.html.md#wary.util.parse_version_constraint)(constraint) | Parse a version constraint like '>=1.0.0' into operator and version. |
| [`save_config`](_autosummary/wary.util.html.md#wary.util.save_config)(config[, config_path])   | Save configuration to YAML file.                                     |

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


# _autosummary/wary.watcher.html.md

# wary.watcher

Version watching and monitoring for wary.

### Classes

| [`VersionWatcher`](_autosummary/wary.watcher.html.md#wary.watcher.VersionWatcher)([store_path])   | Watch packages for new releases.   |
|---------------------------------------------------------------------------------|------------------------------------|

### *class* wary.watcher.VersionWatcher(store_path=None)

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


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-23 23:52 UTC** from commit 37036d2 on branch main, for **wary 0.0.4** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.4) is ahead of the latest release on PyPI (0.0.3): these docs describe unreleased code.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 37036d23c238100ff80a4d7e513e89d1dcfe463e |
| Branch              | main                                     |
| Tags at this commit | 0.0.4                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/wary       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/wary                                                               |
| Run          | 51467299963                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 2d7b967da2972590c4451e98e13091e20eb69bce (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                             |
|---------------|-----------------------------|
| theme         | auto (Sphinx theme shibuya) |
| accent        | #20691f                     |
| api_generator | autosummary                 |
| ignore        | tests/, scrap/, examples/   |
| agent_outputs | true                        |
| aggregates    | md                          |
| ai_artifacts  | true                        |

## Package on PyPI

Latest release: 0.0.3, older than the documented version (0.0.4).

## Reproduce

```bash
git clone https://github.com/thorwhalen/wary && cd wary
git checkout 37036d23c238100ff80a4d7e513e89d1dcfe463e
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


