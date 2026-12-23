# wary.orchestrator

Test orchestration for wary.

### Classes

| [`TestOrchestrator`](#wary.orchestrator.TestOrchestrator)([results_ledger])   | Orchestrate test runs for dependent packages.   |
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
  [`TestResult`](wary.base.html.md#wary.base.TestResult)

#### test_all_dependents(upstream_package, upstream_version, graph)

Test all registered dependents of a package.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](wary.base.html.md#wary.base.TestResult)]
