# wary.ledger

Test results ledger for wary.

### Classes

| [`ResultsLedger`](#wary.ledger.ResultsLedger)([store_path])   | Store test results with test_id as key.   |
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
  [`TestResult`](wary.base.html.md#wary.base.TestResult) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### query_results(upstream_package=None, downstream_package=None, status=None, after=None)

Query results with filters.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`TestResult`](wary.base.html.md#wary.base.TestResult)]
