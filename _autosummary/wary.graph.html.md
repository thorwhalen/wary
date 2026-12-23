# wary.graph

Dependency graph management for wary.

### Functions

| [`build_graph_from_librariesio`](#wary.graph.build_graph_from_librariesio)(package_name, ...)   | Build dependency graph using Libraries.io API.   |
|----------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`build_graph_from_pipdeptree`](#wary.graph.build_graph_from_pipdeptree)([packages])           | Build local dependency graph using pipdeptree.   |

### Classes

| [`DependencyGraph`](#wary.graph.DependencyGraph)([store_path])   | Store dependency edges with upstream package as key.   |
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
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](wary.base.html.md#wary.base.DependencyEdge)]

#### get_dependents(upstream)

Get all packages that depend on upstream.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`DependencyEdge`](wary.base.html.md#wary.base.DependencyEdge)]

#### register_dependent(upstream, downstream, constraint='', test_command='pytest', contact='', \*\*metadata)

Register a new dependent package.

### wary.graph.build_graph_from_librariesio(package_name, api_key, depth=1)

Build dependency graph using Libraries.io API.

Docs: [https://libraries.io/api](https://libraries.io/api)

* **Return type:**
  [`DependencyGraph`](#wary.graph.DependencyGraph)

### wary.graph.build_graph_from_pipdeptree(packages=None)

Build local dependency graph using pipdeptree.

This gives you dependencies of installed packages,
but we need to invert it for reverse dependencies.

* **Return type:**
  [`DependencyGraph`](#wary.graph.DependencyGraph)
