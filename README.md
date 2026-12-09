<div align="center">

<figure>
  <img src="resources/img/logo.png" alt="PackY logo" width="160px"/>
</figure>

# PackY

</div>

<p align="center">
  <strong>A simple and intuitive application for creating batch file archives.</strong>
</p>

<p align="center">
  <a rel="license" href="https://www.gnu.org/licenses/gpl-3.0.en.html"><img alt="license" src="https://img.shields.io/badge/license-GNU_GPLv3-brightgreen"></a>
  <img alt="platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey">
  <img alt="stack" src="https://img.shields.io/badge/stack-Python3%20%7C%20PySide6-blue">
  <img alt="status" src="https://img.shields.io/badge/status-in_dev-orange">
  <a rel="ci" href="https://github.com/mnchapel/cooking/actions"><img alt="GitHub Actions Workflow Status" src="https://img.shields.io/github/actions/workflow/status/mnchapel/cooking/pages-build-deployment?logo=github&label=Build/CI"></a>
  <img alt="GitHub deployments" src="https://img.shields.io/github/deployments/mnchapel/cooking/pages-build-deployment?logo=github&label=deployment">
  <img alt="Codecov" src="https://img.shields.io/codecov/c/github/mnchapel/cooking?logo=codecov">
  <img alt="No Vibe-Coding" src="https://custom-icon-badges.demolab.com/badge/No Vibe Coding-2f2f2f?logo=non-ai&logoColor=white">
</p>

PackY is a simple and intuitive application designed to create batch file archives. A common use case is to archive configuration files from installed softwares into separate containers, all grouped within a single directory. This project is currently under development, and this page will be updated with additional information over time.

<p align="center">
  <a href="#-features">Features</a> &nbsp;&bull;&nbsp;
  <a href="#-overview">Overview</a> &nbsp;&bull;&nbsp;
  <a href="#-installation">Installation</a> &nbsp;&bull;&nbsp;
  <a href="#-usage">Usage</a> &nbsp;&bull;&nbsp;
  <a href="#️-development">Development</a> &nbsp;&bull;&nbsp;
  <a href="#-resources">Resources</a> &nbsp;&bull;&nbsp;
  <a href="#-contributing">Contributing</a> &nbsp;&bull;&nbsp;
  <a href="#️-roadmap">Roadmap</a> &nbsp;&bull;&nbsp;
  <a href="#️-credits">Credits</a> &nbsp;&bull;&nbsp;
  <a href="#️-license">License</a>
</p>

## ✨ Features

- **Designed for backups** - PackY was originally created as a tool to archive application data prior to backup operations.
- **A simple and practical tool** - PackY intentionally offers a limited set of features to remain accessible to everyone and easy to use.
- **High-quality code** - Thanks to strict linting rules and rigorous testing, the software is built on a reliable and robust codebase. The code aims to be as Pythonic as possible.

## 💠 Overview

### Screenshots

**TODO**

### Built with

- [Miniconda](https://www.anaconda.com/docs/getting-started/miniconda/main) - The package and environment manager
- [Python3](https://www.python.org/) - The programming language
- [PySide6](https://doc.qt.io/qtforpython-6/index.html) and [its tools](https://doc.qt.io/qtforpython-6/tools/index.html) - UI Qt framework for Python (in [pythonic version](https://doc.qt.io/qtforpython-6/considerations.html#features)).
- [JSON Schema in Python](https://pypi.org/project/jsonschema/) - An implementation of JSON Schema validation for Python
- [PyYAML](https://pypi.org/project/PyYAML/) - YAML parser
- [pytest](https://docs.pytest.org/en/stable/index.html) and [pytest-qt](https://pypi.org/project/pytest-qt/) - A framework for unit tests
- [pipreqs](https://pypi.org/project/pipreqs/) - A requirements.txt file generator for any project based on imports
- [PyInstaller](https://pypi.org/project/pyinstaller/) - Tool to bundle the app and all its dependencies into a single package
- [Inno Setup](https://jrsoftware.org/isinfo.php) - An installation builder for Windows applications
- [Ruff](https://docs.astral.sh/ruff/) - A code formatter and linter used to catch bugs

## 💾 Installation

### Install on Windows

1. Go to the [PackY download page](https://github.com/mnchapel/packy/releases), then download the `PackYInstaller-x.x.x.x.exe` installer.

2. Run the downloaded file to proceed with the installation.

### Install on Linux

The application is currently only available for Windows. A Linux version is planned and will be available in a future release.

### Install on macOS

The application is currently only available for Windows. A macOS version is planned and will be available in a future release.

### Build from source

## 📖 Usage

## 🛠️ Development

### Prerequisites

To build, test, and deploy PackY, the following tools are required:

- [Conda or Miniconda (latest version)](https://anaconda.org/).
- [Python 3.14 or later](https://www.python.org/).
- [The pip package management tool](https://www.anaconda.com/docs/getting-started/working-with-conda/packages/pip-install).

To verify that Conda, Python, and pip are installed, open a terminal and run:

```bash
conda --version
python --version
pip --version
```

If all commands return a version number, the installation is successful.

If an error occurs, download and install Miniconda by following the [official documentation](https://www.anaconda.com/docs/getting-started/miniconda/install/overview).

### Development tools

The application is primarily developed using Visual Studio Code, as Qt which provides useful integration tools that speed up development and simplify debugging.

[Visual Studio Code](https://code.visualstudio.com/) is therefore recommended, along with the following extensions:

- [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) (see [the documentation](https://github.com/Microsoft/vscode-python)).
- [Python Debugger](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy) (see [the documentation](https://github.com/microsoft/vscode-python-debugger)).
- [Python Environments](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-python-envs) (see [the documentation](https://github.com/microsoft/vscode-python-environments)).
- [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) (see [the documentation](https://github.com/microsoft/pylance-release)).
- [Qt Python Extension Pack](https://marketplace.visualstudio.com/items?itemName=TheQtCompany.qt-python-pack) (see [the documentation](https://doc.qt.io/qtforpython-6/tools/vscode-ext.html)).
- [Ruff extension](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff) (see [the documentation](https://docs.astral.sh/ruff/)).

For UI design, [Qt Designer](https://doc.qt.io/qt-6/qtdesigner-manual.html) is recommended, as well as [Qt Linguist](https://doc.qt.io/qt-6/qtlinguist-index.html) for editing translation files.

### Setup the environment

1. Get the project using one of these methods:

    - [Download the repository as a ZIP archive](https://github.com/mnchapel/packy/archive/refs/heads/main.zip) , then extract its contents to any folder.
    - Clone the repository with Git:

      ```bash
      git clone https://github.com/mnchapel/cooking.git
      ```

2. Open a terminal in the folder containing the downloaded project, then create and activate a virtual environment with Conda:

    ```bash
    conda create -n <ENV_NAME> python=<PYTHON_VERSION>
    conda activate <ENV_NAME>
    ```

    Replace the following:

    - `<ENV_NAME>` : A meaningful name for the environment.
    - `<PYTHON_VERSION>` : The installed Python version (PackY use Python 3.14.3).

3. Install the dependencies using one of the following methods:

    - To install them *all at once*:

      ```bash
      pip install -r requirements.txt
      ```

    - To install them *one by one*:

      ```bash
      pip install pyside6==6.11.0
      pip install pyyaml==6.0.3
      pip install jsonschema==4.26.0
      pip install pytest==9.0.3
      pip install pytest-mock==3.15.1
      pip install pytest-qt==4.5.0
      ```

4. Regenerate the Qt Python stub files using the `pyside6-genpyi` tool to enable the `snake_case` features and properties in the Qt API:

    ```bash
    pyside6-genpyi all --feature snake_case true_property
    ```

    For more information about the feature, see:

    - [Motivation behind the feature](https://doc.qt.io/qtforpython-6/developer/feature-motivation.html).
    - [pyside6-genpyi command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-genpyi.html).

5. Verify that the installation was successful by running PackY:

    ```bash
    python "main.py"
    ```

    The PackY development environment is now ready.

### Building

Building the application involves compiling resources (QRC files), UI files, and QML files into python files, and TS files into a binary form (QM files) that PySide can interpret, using the `build` subcommand of the [`pyside6-project` tool](https://doc.qt.io/qtforpython-6/tools/pyside-project.html). This Qt subcommand implicitly calls the [pyside6-lrelease](https://doc.qt.io/qtforpython-6/tools/pyside-lrelease.html), [pyside6-uic](https://doc.qt.io/qtforpython-6/tools/pyside-uic.html), and [pyside6-rcc](https://doc.qt.io/qtforpython-6/tools/pyside-rcc.html) commands.

To determine which files to compile, the `build` subcommand scans the list of files defined in the `tool.pyside6-project.files` table of the `pyproject.toml` file. This list must therefore always be kept up to date. Unfortunately, by default this process is manual; for this reason, the project provides the `update_pyproject_file.py` script, which scans the source files and updates the table accordingly. This script must be executed before running the `build` subcommand. Similarly, the translation files (TS files in the `i18n/` directory) must be up to date and contain all application strings before being converted into a binary form (QM files). To ensure this, a scan of the source code is performed to extract any missing strings.

Before running all these operations and building the project, it is recommended, at least the first time, to perform a full cleanup of files that may have been generated by a previous build. To **clean Packy**, open a terminal in the project's Conda virtual environment, then run the following command:

```bash
pyside6-project clean "pyproject.toml"
```

In VS Code, the `PackY: Clean` task can also be used to run these commands.

Then, to **build PackY**, run the following commands:

```bash
# Update the PyProject file (pyproject.toml)
python "scripts/update_pyproject_file.py" --relative-to "." --include-directory "i18n" --include-directory "packy" --include-file "resources/packy.qrc" --include-file "main.py"
# Update translation files (TS files in `i18n/`)
pyside6-lupdate -extensions "ui,py,qs,qml,qrc" -sort-messages -recursive -locations relative -tr-function-alias "QT_TR_NOOP+=PACKY_TR_NOOP,QT_TRANSLATE_NOOP+=PACKY_TRANSLATE_NOOP" . -ts "@i18n/translations.txt"
# Build the project
pyside6-project build "pyproject.toml"
```

In VS Code, the `PackY: Build` task can be used to build the project and run these commands. Also, the update script can be executed independently using the `PackY: Update PyProject file` task, and the translation files can be updated independently using the `PackY: Update translation files` task. The `PackY: Build` task runs these two tasks beforehand to complete the entire process.

To compile only the UI files, run the command `python "scripts/convert_ui_to_py.py"`, or, from VS Code, use the `PackY: Compile .ui` task. This method is, however, *deprecated* in favor of `PackY: Build`.

More information about these commands can be found in the [Useful commands](#useful-commands) section.

### Testing

Unit and functional tests are located in the `tests/` directory and test data in `tests/data/`. Each Python module to be tested must have its own dedicated test file. Test files follow the naming convention `test_<SCRIPT_NAME>.py`, where `<SCRIPT_NAME>` is the name of the module under test written in snake_case.

Tests are written using the [pytest](https://docs.pytest.org/en/stable/index.html), [pytest-mock](https://pytest-mock.readthedocs.io/en/latest/) and [pytest-qt](https://pypi.org/project/pytest-qt/) libraries. Each test file is divided into classes containing test functions. Test classes group related tests by functionality, and each test function must verify a single behavior or functionality. Test functions are therefore grouped into classes by functionality.

Test functions follow the naming convention `test_<FUNCTION_NAME>_<SCENARIO>_<EXPECTED_OUTCOME>`, written entirely in snake_case, where:

- `<FUNCTION_NAME>` is the name of the function under test.
- `<SCENARIO>` describes the test scenario.
- `<EXPECTED_OUTCOME>` describes the expected result.

To **run the tests**, follow these steps:

1. Open a terminal in the folder containing the project, then activate a virtual environment with Conda:

    ```bash
    conda activate <ENV_NAME>
    ```

    Replace the following:

    - `<ENV_NAME>`: The name of the previously configured environment.

2. Run the test suite:

    ```bash
    pytest
    ```

In VS Code, the `PackY: Test` task can be used to run the test suite and execute these commands automatically. The [Python extension](https://code.visualstudio.com/docs/python/testing) can also be used to benefit from its built-in test discovery and code coverage visualization.

The document [*Writing test case scenario*](docs/writing_test_case_scenario.md) in `docs/` can help with writing tests.

### Deployment

Before deploying the application, it is important to ensure that all tests pass in order to meet the required minimum quality standards.

**Prerequisites**:

- [pipreqs](https://pypi.org/project/pipreqs/)
- [PyInstaller](https://pypi.org/project/pyinstaller/)
- [Inno Setup](https://jrsoftware.org/isinfo.php)

If the **prerequisites are not met**, [install Inno Setup](https://jrsoftware.org/isdl.php), then install the `pipreqs` and `PyInstaller` packages using the following commands:

```bash
pip install pipreqs
pip install pyinstaller
```

The deployment of PackY takes place in **two successive phases**:

- The generation of the [requirements file](https://pip.pypa.io/en/stable/reference/requirements-file-format/) `requirements.txt`, only if a new package has been added, since the pre-filled file already includes all dependencies.
- The creation of the installer.

To **deploy PackY**, follow these steps:

1. Optionally: Only if a new package has been added, generate a new requirements file using the following steps:

    1. Generate a preview of the dependencies that will be written to the file using the `pipreqs --print` command, then verify its contents.

    2. Export the requirements file using the `pipreqs --savepath requirements.txt` command, then verify its contents again.

2. Create an executable with PyInstaller: [**OUTDATED: will be replaced by PySide deploy**]

    1. Update the version in the `resources/yaml/metadata.yml` file.

    2. Create a version file and run PyInstaller with the following commands:

        ```bash
        create-version-file resources/yaml/metadata.yml --outfile packy_version.txt
        pyinstaller packy.spec
        ```

3. Create an installer with Inno Setup:

    1. Open the project in the `setup/inno_setup/` folder.

    2. Modify the value of the `MyAppVersion` variable.

    3. Modify the value of the `OutputBaseFilename` variable.

    4. Build the installer.

### Useful commands

Several *commands* and *scripts* are available for developing this project, including building the application, generating documentation, running tests, and deploying it. The scripts are stored in the `scripts/` folder, and the commands can be run from a terminal.

For VS Code users, all commands are defined as [**Visual Studio Code** tasks](https://code.visualstudio.com/docs/debugtest/tasks)** in `.vscode/tasks.json` and can be launched from the [command palette](https://code.visualstudio.com/docs/editor/tasks).

The usage of commands and scripts is described below in the order of a typical development workflow. They must be executed from the root project directory:

- To **clean** build artifacts (remove compiled files in `packy/ui/` and the contents of the `build/` and `docs/` directories):

  ```bash
  pyside6-project clean "pyproject.toml"
  ```

  - VS Code task: `PackY: Clean`.
  - [pyside6-project command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-project.html).

- To **build** the project (automatically updates the PyProject file and the translation files, then compiles resources (QRC files), UI files, and QML files into Python files, and TS files into a binary form (QM files)):

  ```bash
  # Update the PyProject file (pyproject.toml)
  python "scripts/update_pyproject_file.py" --relative-to "." --include-directory "i18n" --include-directory "packy" --include-file "resources/packy.qrc" --include-file "main.py"
  # Update translation files (TS files in `i18n/`)
  pyside6-lupdate -extensions "ui,py,qs,qml,qrc" -sort-messages -recursive -locations relative -tr-function-alias "QT_TR_NOOP+=PACKY_TR_NOOP,QT_TRANSLATE_NOOP+=PACKY_TRANSLATE_NOOP" . -ts "@i18n/translations.txt"
  # Build the project
  pyside6-project build "pyproject.toml"
  ```

  - VS Code task: `PackY: Build` (also calls tasks `PackY: Update PyProject file` and `PackY: Update translation files` beforehand).
  - **Note:** the `pyside6-project build` Qt command implicitly calls the `pyside6-lrelease`, `pyside6-uic` and `pyside6-rcc` commands.
  - [pyside6-project command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-project.html).
  - [pyside6-lrelease command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-lrelease.html) and [its options](https://doc.qt.io/qt-6/linguist-lrelease.html)
  - [pyside6-uic command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-uic.html) and [its options](https://doc.qt.io/qt-6/uic.html).
  - [pyside6-rcc command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-rcc.html) and [its options](https://doc.qt.io/qt-6/rcc.html).

- To **update PyProject file**, and more specifically the 'tool.pyside6-project.files' section in the `pyproject.toml` file (automatically called by the build command):

  ```bash
  python "scripts/update_pyproject_file.py" --relative-to "." --include-directory "i18n" --include-directory "packy" --include-file "resources/packy.qrc" --include-file "main.py"
  ```

  - VS Code task: `PackY: Update PyProject file`.

- To **update translation files** (scan the source code to extract strings and populate the translation (.ts) files in the `i18n/` directory; automatically called by the build command):

  ```bash
  pyside6-lupdate -extensions "ui,py,qs,qml,qrc" -sort-messages -recursive -locations relative -tr-function-alias "QT_TR_NOOP+=PACKY_TR_NOOP,QT_TRANSLATE_NOOP+=PACKY_TRANSLATE_NOOP" . -ts "@i18n/translations.txt"
  ```

  - VS Code task: `PackY: Update translation files`.
  - **Note:** this command does not rely on the `pyproject.toml` file to identify source files, but instead performs a direct scan of the file system, so it is not necessary to update it beforehand.
  - [pyside6-lupdate command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-lupdate.html) and [its options](https://doc.qt.io/qt-6/linguist-lupdate.html).

- To **add a new translation file** (create a TS file for a specific language in the `i18n/` directory, and reference it in `i18n/translations.txt`):

  ```bash
  pyside6-lupdate -source-language "en-US" -target-language "<ISO_LOCAL_CODE>" -ts "i18n/packy_<ISO_LOCAL_CODE>.ts"
  echo i18n/packy_<ISO_LOCAL_CODE>.ts>>"i18n/translations.txt"
  ```

  Where `<ISO_LOCAL_CODE>` is an ISO locale code following the format `<LANG_CODE>-<COUNTRY_CODE>`. A full list can be found [here](https://simplelocalize.io/data/locales/).

  - VS Code task: `PackY: Add new translation file`.
  - **Note:** This task should not be used independently, but only as part of the [procedure for adding a translation file](#add-translations).
  - [pyside6-lupdate command documentation](https://doc.qt.io/qtforpython-6/tools/pyside-lupdate.html) and [its options](https://doc.qt.io/qt-6/linguist-lupdate.html).

- To manually **compile .ui** files (*deprecated* in favor of `PackY: Build`):

  ```bash
  python "scripts/convert_ui_to_py.py"
  ```

  - VS Code task: `PackY: Compile .ui`.

- To **run** the PackY application (execute the main file):

  ```bash
  python "main.py"
  ```

  - VS Code task: `PackY: Run`.

- To **run the tests** (execute the `pytest` command):

  ```bash
  pytest
  ```

  - VS Code task: `PackY: Test`.

- To **generate the documentation**:

  ```bash
  ```

  - VS Code task: `PackY: Doc`.

- To **deploy the application** in production (produce the final executable):

  ```bash
  # The application must be rebuilt before deployment
  pyside6-project build "pyproject.toml"
  pyside6-deploy "main.py" --config-file "build/pysidedeploy.spec" --verbose --dry-run --keep-deployment-files --name "PackY"
  ```

  - VS Code task: `PackY: Deploy`.
  - [pyside6-deploy command documentation](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html).

- Some additional useful commands for development:

  ```bash
  # Generate Qt Python stub files for pythonic UI. More options on <https://doc.qt.io/qtforpython-6/tools/pyside-genpyi.html>
  pyside6-genpyi all --feature snake_case true_property

  # Generate the requirements file
  pipreqs --savepath requirements.txt
  ```

### Project structure

```text
project-root/
├── .vscode/                       # IDE workspace configuration
│   ├── extension.json             # Recommended VS Code extensions to use
│   ├── launch.json                # VS Code debugging configuration
│   ├── settings.json              # Local VS Code settings
│   └── tasks.json                 # Custom build and automation tasks for VS Code
├── build/                         # Generated files used during build and deployment processes
├── docs/                          # Project documentation (Markdown files)
├── i18n/                          # Internationalization files (translations, locale resources)
├── logs/                          # Application runtime logs and debugging output
├── packy/                         # Main application source code
│   ├── models/                    # Qt models used by the application
│   ├── ui/                        # Qt Designer .ui files (interface definitions)
│   ├── utils/                     # Shared utilities, helpers, and common functions
│   ├── views/                     # UI components and view logic
│   └── main.py                    # Application entry point and initialization logic
├── resources/                     # Static resources used by the application
│   ├── img/                       # Images, icons, and graphical assets
│   ├── json/                      # JSON configuration and schema files
│   └── yaml/                      # YAML configuration and metadata files
├── scripts/                       # Utility scripts for development, build, and automation tasks
├── tests/                         # Unit, functional, and integration tests
├── tmp/                           # Temporary files generated during development or runtime
├── CHANGELOG.md                   # Project changelog (version history and notable changes)
├── CODE_OF_CONDUCT.md             # Contribution guidelines and community standards
├── LICENSE.md                     # Project license information
├── packy.spec                     # PyInstaller configuration file for building the executable
├── pyproject.toml                 # Project configuration (build system, test, dependencies, tools)
├── README.md                      # Project overview and main documentation
├── requirements.txt               # List of Python dependencies required to run the project
├── ruff.toml                      # Linting and code formatting configuration (Ruff)
└── setup.py                       # Setup script for packaging and distributing the project
```

### Code conventions

The PackY codebase must follow the [PEP 8 style guide](https://peps.python.org/pep-0008/), the existing naming conventions, and the [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) for docstrings. Linting and formatting is performed using [Ruff](https://docs.astral.sh/ruff/) with the `ruff.toml` file located at the project root.

When using VS Code, the [Ruff extension](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff) is strongly recommended to display issues and format the code using the `Ruff: Format document` and `Ruff: Format imports` commands. Similarly, the [Pylance extension](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) is strongly recommended for static type checking.

Coding style:

- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) for docstrings

Code formatting:

- [Ruff](https://docs.astral.sh/ruff/)

Code linting:

- [Ruff](https://docs.astral.sh/ruff/)
- [Pylance](https://github.com/microsoft/pylance-release)

### Commit message guidelines

Git commit messages should follow the [Conventional Commits specification](https://www.conventionalcommits.org/) to maintain a clear and informative project history:

- `feat`: New features.
- `fix`: Bug fixes.
- `docs`: Documentation updates.
- `style`: Code style changes.
- `refactor`: Code refactoring without changing functionality.
- `test`: Adding or modifying tests.
- `chore`: Maintenance tasks.
- `merge`: Merging branches or pull requests. Examples:
  - `merge: feature-branch-xxx into feature-branch`
  - `merge: remote feature-branch into local feature-branch`
  - `merge: pull request #12 from feature-branch`

## 📚 Resources

General links:

- [PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Conventional Commits specification](https://www.conventionalcommits.org/)

Sphinx documentation:

- [reStructuredText](https://www.sphinx-doc.org/en/master/usage/restructuredtext/index.html)
- [The Python Domain](https://www.sphinx-doc.org/en/master/usage/domains/python.html)

Qt documentation:

- [Qt for Python](https://doc.qt.io/qtforpython-6/index.html)
- [Qt Extension for VS Code](https://doc-snapshots.qt.io/vscodeext-dev/index.html)
- [Qt Python VS Code Extension](https://doc.qt.io/qtforpython-6/tools/vscode-ext.html)
- [Qt Designer for UI design](https://doc.qt.io/qt-6/qtdesigner-manual.html)
- [Qt Linguist for translation](https://doc.qt.io/qt-6/qtlinguist-index.html).
- [PySide6 Tools](https://doc.qt.io/qtforpython-6/tools/index.html)
- [PySide Tutorials](https://doc.qt.io/qtforpython-6/tutorials/index.html)
- [Inno Setup](https://jrsoftware.org/ishelp.php)

Other tools documentation:

- [Python JSON Schema](https://github.com/python-jsonschema/jsonschema)
- [JSON Schema](https://json-schema.org/)
- [PyYAML](https://pyyaml.org/)
- [pytest](https://docs.pytest.org/en/stable/index.html)
- [pytest-mock](https://pytest-mock.readthedocs.io/en/latest/)
- [pytest-qt](https://pypi.org/project/pytest-qt/)
- [pipreqs](https://github.com/bndr/pipreqs)
- [PyInstaller](https://pyinstaller.org/en/stable/)
- [Ruff](https://docs.astral.sh/ruff/)
- [Python VS Code extension](https://github.com/Microsoft/vscode-python)
- [Python Debugger VS Code extension](https://github.com/microsoft/vscode-python-debugger)
- [Python Environments VS Code extension](https://github.com/microsoft/vscode-python-environments)
- [Pylance VS Code extension](https://github.com/microsoft/pylance-release)

## 🤝 Contributing

Whether you have ideas to share, bugs to report, or features to implement, your contributions are welcome. There are several ways you can help, and any contributions, no matter how small, is greatly appreciated. You will be properly credited in the README - a big thank you to everyone who has contributed so far.

### Code of conduct

Help us keep PackY open and inclusive. Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md).

### Add translations

If you speak another language, then adding translations will help make PackY available to non-native English speakers. This is a very quick and easy task, as all application text is located in `i18n/packy_en-US.ts`; simply follow the preparation steps below and use the [Qt Linguist](https://doc.qt.io/qt-6/qtlinguist-index.html) software to translate the various entries. You don't have to translate it all, as any missing attributes will just fallback to English.

**Prerequisites**:

- [Qt Linguist](https://doc.qt.io/qt-6/qtlinguist-index.html) (usually installed along with Qt)

Before starting the translation process, it is necessary to ensure that the translation file for the target language (a file in [TS format](https://doc.qt.io/qt-6/linguist-ts-file-format.html)) exists in the `i18n/` folder. Such a file is named using the ISO locale code following the format `packy_<LANG_CODE>-<COUNTRY_CODE>.ts`. The `<LANG_CODE>` part is a two-letter language code from the [ISO 639](https://en.wikipedia.org/wiki/List_of_ISO_639_language_codes) standard, and the `<COUNTRY_CODE>` part is a two-letter country code from the [ISO 3166-1](https://en.wikipedia.org/wiki/ISO_3166-1) standard. For example: 'fr_FR', 'en-US', 'de-DE', etc.

In addition, each translation file is referenced in the *lst-file* `i18n/translations.txt` so that it is included in the string update process for the [build process](#building) (the [`lupdate` command](https://doc.qt.io/qt-6/linguist-lupdate.html) uses it as an output argument). The build process will, among other things, rescan the code to extract strings and update the translation files (i.e., the TS files), then compile them into a compact binary format and store them as QM files (in the `i18n/` directory using the [`pyside6-lrelease` command](https://doc.qt.io/qtforpython-6/tools/pyside-lrelease.html)), which PackY will use directly. This format provides extremely fast lookup for translations compared to TS files. QM files are treated as resources (QRC files) and are therefore referenced in `resources/packy.qrc`.

If the target language file does not have an associated file, it must be created from the reference translation file `i18n/packy_en-US.ts`, which serves as the source text for all translations. It contains the original text of PackY.

Follow these steps (from the [official procedure](https://doc.qt.io/qt-6/linguist-creating-ts-files.html)) to **add a new translation file** to PackY :

1. Create the TS file for the target language in the `i18n/` folder and reference it in `i18n/translations.txt` by running the `PackY: Add new translation file` task or by executing the following commands in a terminal:

    ```bash
    pyside6-lupdate -source-language "en-US" -target-language "<ISO_LOCAL_CODE>" -ts "i18n/packy_<ISO_LOCAL_CODE>.ts"
    echo i18n/packy_<ISO_LOCAL_CODE>.ts>>"i18n/translations.txt"
    ```

    Replace the following:

    - `<ISO_LOCAL_CODE>` : An ISO locale code following the format `<LANG_CODE>-<COUNTRY_CODE>`. A full list can be found [here](https://simplelocalize.io/data/locales/).

2. Run a scan of the source code to extract strings and populate the new translation file:

    ```bash
    pyside6-lupdate -extensions "ui,py,qs,qml,qrc" -sort-messages -recursive -locations relative -tr-function-alias "QT_TR_NOOP+=PACKY_TR_NOOP,QT_TRANSLATE_NOOP+=PACKY_TRANSLATE_NOOP" . -ts "i18n/packy_<ISO_LOCAL_CODE>.ts"
    ```

    Replace the following:

    - `<ISO_LOCAL_CODE>` : The same ISO locale code used in step 1.

3. Generate the QM file (a compact binary format that the localized application uses pour extremely fast lookup for translations) out of TS file:

    ```bash
    pyside6-lrelease "i18n/packy_<ISO_LOCAL_CODE>.ts" -qm "i18n/packy_<ISO_LOCAL_CODE>.qm"
    ```

    Replace the following:

    - `<ISO_LOCAL_CODE>` : The same ISO locale code used in step 1.

4. Using a text editor or [Qt Designer](https://doc.qt.io/qt-6/qtdesigner-manual.html), open the resource file `resources/packy.qrc` and add the path to the generated QM file inside the `/i18n` prefix, using the locale as the alias:

    ```xml
    <qresource prefix="/i18n">
      ...
      <file alias="<ISO_LOCAL_CODE>">../i18n/packy_<ISO_LOCAL_CODE>.qm</file>
    </qresource>
    ```

5. Save the changes. The new translation file is now integrated into PackY.

Translation of PackY text is done using [Qt Linguist](https://doc.qt.io/qt-6/qtlinguist-index.html), provided with Qt. But before starting, it is necessary to make sure that the translation files are up to date by running the dedicated command.

Follow these steps to **translate PackY text**:

1. Update the translation files (TS files) by running the `PackY: Update translation files` task or by executing the following command in a terminal:

    ```bash
    pyside6-lupdate -extensions "ui,py,qs,qml,qrc" -sort-messages -recursive -locations relative -tr-function-alias "QT_TR_NOOP+=PACKY_TR_NOOP,QT_TRANSLATE_NOOP+=PACKY_TRANSLATE_NOOP" . -ts "@i18n/translations.txt"
    ```

2. Launch Qt Linguist, then open the TS file for the desired language located in the `i18n/` directory.

3. For each text entry, fill in the **Translation to...** field with the translation of the **Source text**, then validate it by pressing **Ctrl+Enter** or by clicking the corresponding button. Help on using the software can be found in the [official documentation](https://doc.qt.io/qt-6/linguist-translators.html).

4. Save the changes and close the software. The updates will appear in PackY the next time it is restarted.

### Submit a PR

Contributing to the codebase or documentation is highly valuable. You can fix bugs, add new features, or improve existing ones:

1. Fork the repository and create a branch from `main`.

2. Implement your changes following the project's coding standards.

3. [Open a pull request](https://github.com/mnchapel/packy/pulls) targeting the `main` branch.

### Report issue

PackY is currently in an alpha version, which means you may encounter bugs during use. If so, you can report the issue by [opening a new issue](https://github.com/mnchapel/packy/issues/new) on this GitHub repository. Please check first that the issue has not already been reported. Include as much detail as possible, such as reproduction steps, screenshots, or logs.

### Join the discussion

Not available yet.

### Star, upvote or leave a review

If you can spare a few seconds to star the project or leave a review, it will help new users discover PackY.

### Code style and commit messages

To ensure consistency throughout the codebase, please follow these guidelines:

- All features and bug fixes must be covered by one or more tests (unit tests).
- The code must follow the [code conventions](#code-conventions).
- Commit messages must follow the [commit message guidelines](#commit-message-guidelines).

## 🗺️ Roadmap

The following features are planned:

- [ ] Add a preview window when clicking on Run.
- [ ] Add an option to check archive integrity.
- [ ] Add an option to pack only modified files since the last snapshot.
- [ ] Add icons to buttons.
- [ ] Add a way to run PackY from the command line.
- [ ] Internationalization.

This application is intended to remain simple, so there are no plans to add many more features.

## ❤️ Credits

### Stack

PackY is built with PySide6, JSON Schema and Ruff. We thank the contributors of all these projects for their awesome work! We also thank Elias Mueller for the build scripts from his project [PySide6-project-template](https://github.com/trin94/PySide6-project-template), which we have partially reused.

### Contributors

This project is maintained and developed by [Marie-Neige Chapel](https://github.com/mnchapel) and [Joseph Garnier](https://www.joseph-garnier.fr/).

## ©️ License

This work is licensed under the terms of the <a href="https://www.gnu.org/licenses/gpl-3.0.en.html" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">GNU GPLv3</a>. See the [LICENSE.md](LICENSE.md) file for details.
