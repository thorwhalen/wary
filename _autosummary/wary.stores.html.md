# wary.stores

Alternative storage backends for wary.

This module provides PostgreSQL-based storage for production use.
The default file-based storage is fine for local/personal use, but
PostgreSQL is recommended for shared/production deployments.

### Classes

| [`PostgresDependencyGraph`](#wary.stores.PostgresDependencyGraph)(connection_string)   | Dependency graph backed by PostgreSQL.   |
|-----------------------------------------------------------------------------------------------|------------------------------------------|
| [`PostgresResultsLedger`](#wary.stores.PostgresResultsLedger)(connection_string)     | Test results backed by PostgreSQL.       |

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
