# wary.base

Core data structures for wary dependency monitoring.

### Classes

| [`DependencyEdge`](#wary.base.DependencyEdge)   | An edge in the dependency graph.                 |
|-------------------------------------------------------------------|--------------------------------------------------|
| [`PackageVersion`](#wary.base.PackageVersion)   | Represents a package at a specific version.      |
| [`TestResult`](#wary.base.TestResult)       | Result of running tests for a dependent package. |

### *class* wary.base.DependencyEdge

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

An edge in the dependency graph.

### *class* wary.base.PackageVersion

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

Represents a package at a specific version.

### *class* wary.base.TestResult

Bases: [`TypedDict`](https://docs.python.org/3/library/typing.html#typing.TypedDict)

Result of running tests for a dependent package.
