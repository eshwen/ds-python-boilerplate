---
icon: lucide/boxes
---

# Useful Packages

The project only declares the dependencies its code uses, which keeps installs fast and Dependabot quiet. Below are
packages that are often useful in data science projects. Add them as you need them (see
[Adding and removing dependencies](uv.md#adding-and-removing-dependencies)).

## Runtime

| Category        | Package                       | Use                                                                      |
|-----------------|-------------------------------|--------------------------------------------------------------------------|
| Data processing | [pandas]                      | DataFrames, if you need its ecosystem. Add `pandas-stubs` to `type` too  |
|                 | [numpy]                       | Arrays and numerical computing                                           |
| Validation      | [pydantic]                    | Data validation and parsing with type hints                              |
|                 | [pydantic-settings]           | Load settings from environment variables and `.env` files                |
|                 | [pandera]                     | Schema validation for pandas and polars DataFrames                       |
| Databases       | [sqlalchemy]                  | SQL toolkit and ORM                                                      |
| APIs            | [fastapi] + [uvicorn]         | Build and serve web APIs                                                 |
|                 | [requests]                    | HTTP client                                                              |
| Modelling       | [scikit-learn]                | Machine learning                                                         |
|                 | [statsmodels]                 | Statistical models and tests                                             |
| Visualisation   | [matplotlib], [seaborn]       | Static plots                                                             |
|                 | [plotly]                      | Interactive plots                                                        |
| Configs         | [pyyaml]                      | Read and write YAML                                                      |
| Terminal        | [colorama]                    | Coloured terminal output                                                 |

For example:

```shell
uv add polars pydantic
```

## Development

| Group     | Package          | Use                                                         |
|-----------|------------------|-------------------------------------------------------------|
| `test`    | [pytest-asyncio] | Run `async` tests                                           |
|           | [pytest-mock]    | The `mocker` fixture, a thin wrapper around `unittest.mock` |
| `jupyter` | [jupyterlab]     | Notebooks                                                   |
|           | [voila]          | Turn notebooks into standalone web apps                     |

Add them to a dependency group with `--group`:

```shell
uv add --group test pytest-asyncio
```

If you add pytest-asyncio, also set `asyncio_mode = "auto"` under `[tool.pytest]` in [pyproject.toml], so async tests
run without a decorator.

To install a new group (like `jupyter`) with `uv sync`, include it in the `dev` group of [pyproject.toml]:

```toml
[dependency-groups]
dev = [
    # ...
    { include-group = "jupyter" },
]
```

[pandas]: https://pandas.pydata.org

[numpy]: https://numpy.org

[pydantic]: https://docs.pydantic.dev

[pydantic-settings]: https://docs.pydantic.dev/latest/concepts/pydantic_settings/

[pandera]: https://pandera.readthedocs.io

[sqlalchemy]: https://www.sqlalchemy.org

[fastapi]: https://fastapi.tiangolo.com

[uvicorn]: https://www.uvicorn.org

[requests]: https://requests.readthedocs.io

[scikit-learn]: https://scikit-learn.org

[statsmodels]: https://www.statsmodels.org

[matplotlib]: https://matplotlib.org

[seaborn]: https://seaborn.pydata.org

[plotly]: https://plotly.com/python/

[pyyaml]: https://pyyaml.org

[colorama]: https://github.com/tartley/colorama

[pytest-asyncio]: https://pytest-asyncio.readthedocs.io

[pytest-mock]: https://pytest-mock.readthedocs.io

[jupyterlab]: https://jupyterlab.readthedocs.io

[voila]: https://voila.readthedocs.io

[pyproject.toml]: https://github.com/eshwen/ds-python-boilerplate/blob/main/pyproject.toml
