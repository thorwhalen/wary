# wary.my_uf

Extensions to uf for features we wish existed.

This module provides utilities for creating web UIs that we’d like
to see in uf. These can be moved to uf later.

### Functions

| [`make_badge`](#wary.my_uf.make_badge)(text[, color])   | Helper to create a badge component.   |
|------------------------------------------------------------------------------|---------------------------------------|
| [`make_card`](#wary.my_uf.make_card)(title, content)   | Helper to create a card component.    |
| [`make_stats`](#wary.my_uf.make_stats)(stats)           | Helper to create a stats component.   |
| [`make_table`](#wary.my_uf.make_table)(columns, rows)   | Helper to create a table component.   |

### Classes

| [`Component`](#wary.my_uf.Component)(type, content[, props])   | Base UI component.          |
|--------------------------------------------------------------------------------------|-----------------------------|
| [`ComponentType`](#wary.my_uf.ComponentType)(\*values)             | Types of UI components.     |
| [`Page`](#wary.my_uf.Page)(title, components[, styles])   | A web page with components. |
| [`SimpleApp`](#wary.my_uf.SimpleApp)([title])                  | A simple web app builder.   |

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
  [`Component`](#wary.my_uf.Component)

### wary.my_uf.make_card(title, content)

Helper to create a card component.

* **Return type:**
  [`Component`](#wary.my_uf.Component)

### wary.my_uf.make_stats(stats)

Helper to create a stats component.

* **Return type:**
  [`Component`](#wary.my_uf.Component)

### wary.my_uf.make_table(columns, rows)

Helper to create a table component.

* **Return type:**
  [`Component`](#wary.my_uf.Component)
