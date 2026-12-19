# reqstool-python-poetry-plugin

[![Commit Activity](https://img.shields.io/github/commit-activity/m/reqstool/reqstool-python-poetry-plugin?label=commits&style=for-the-badge)](https://github.com/reqstool/reqstool-python-poetry-plugin/pulse)
[![GitHub Issues](https://img.shields.io/github/issues/reqstool/reqstool-python-poetry-plugin?style=for-the-badge&logo=github)](https://github.com/reqstool/reqstool-python-poetry-plugin/issues)
[![License](https://img.shields.io/github/license/reqstool/reqstool-python-poetry-plugin?style=for-the-badge&logo=opensourceinitiative)](LICENSE)
[![Build](https://img.shields.io/github/actions/workflow/status/reqstool/reqstool-python-poetry-plugin/build.yml?style=for-the-badge&logo=github)](https://github.com/reqstool/reqstool-python-poetry-plugin/actions/workflows/build.yml)
[![PyPI](https://img.shields.io/pypi/v/reqstool-python-poetry-plugin?style=for-the-badge&logo=pypi)](https://pypi.org/project/reqstool-python-poetry-plugin/)

Requirements traceability for developers and AI agents, from requirement to code to passing test.

The reqstool Poetry plugin runs during `poetry build`. It scans your code for [reqstool-python-decorators](https://reqstool.github.io/reqstool-python-decorators/) `@Requirements` and `@SVCs`, writes `annotations.yml`, and adds the reqstool dataset and a `reqstool_config.yml` to the sdist. The [reqstool](https://reqstool.github.io/reqstool-client/) client reads the result.

## Install

Requires Python 3.13 or later and Poetry 2. Declare the plugin in `pyproject.toml`:

```toml
[tool.poetry.requires-plugins]
reqstool-python-poetry-plugin = "*"
```

Run `poetry install` twice: the first run installs the plugin, the second adds the `include` entries for the reqstool files to `pyproject.toml`.

## Example

Configure the plugin in `pyproject.toml`:

```toml
[tool.reqstool]
sources = ["src", "tests"]
test_results = ["build/**/junit.xml"]
dataset_directory = "docs/reqstool"
```

Run the tests with JUnit output, then build:

```bash
poetry run pytest --junitxml=build/test-results/junit.xml
poetry build
```

## Documentation

The [reqstool-python-poetry-plugin documentation](https://reqstool.github.io/reqstool-python-poetry-plugin/) covers the install options, the Poetry version constraint, the files in the sdist and all options.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
