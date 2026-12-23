# wary.my_qh

Extensions to qh for features we wish existed.

This module provides utilities for creating REST APIs that we’d like
to see in qh. These can be moved to qh later.

### Functions

| [`auto_api`](#wary.my_qh.auto_api)(obj[, prefix])                       | Automatically create API endpoints from an object's methods.   |
|------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| [`create_flask_from_functions`](#wary.my_qh.create_flask_from_functions)(functions[, ...]) | Create a Flask app from a dictionary of functions.             |
| [`json_api`](#wary.my_qh.json_api)(func)                                | Decorator to make a function return JSON responses.            |
| [`require_auth`](#wary.my_qh.require_auth)([api_key_header])                | Decorator to require API key authentication.                   |

### Classes

| [`SimpleAPI`](#wary.my_qh.SimpleAPI)([title, version])   | A simple REST API builder.   |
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
