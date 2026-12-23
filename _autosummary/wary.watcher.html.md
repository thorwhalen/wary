# wary.watcher

Version watching and monitoring for wary.

### Classes

| [`VersionWatcher`](#wary.watcher.VersionWatcher)([store_path])   | Watch packages for new releases.   |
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
