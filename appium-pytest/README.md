# Appium Pytest example
Example of tests with Appium and Pytest frameworks and adapter for Test IT

Uses the optional pytest plugin (`tms_appium_listener` fixture / automatic `on_fail`).

## Setup

1. Install [python version 3.8+](https://www.python.org/downloads/)
2. Clone this repository `git clone https://github.com/testit-tms/python-examples.git && cd python-examples/appium-pytest`
3. Install dependencies `pip install -r requirements.txt`
4. Configure the tests to run in **connection_config.ini** file. [How to configure?](https://github.com/testit-tms/adapters-python/tree/main/testit-adapter-pytest#configuration)
5. Start Appium Server (`http://127.0.0.1:4723`)
6. Run `pytest --testit` to upload the results to TMS

## Project structure

* **tests/** – test files
    * **test_appium_site.py** – simple test examples with [decorators testit-adapter-pytest](https://github.com/testit-tms/adapters-python/tree/main/testit-adapter-pytest#decorators)
* **conftest.py** – Appium driver and companion listener
* **appium_helpers.py** – helpers for Appium capabilities
* **connection_config.ini** - configuration file where specified base options for tests
* **requirements.txt** - list of items to be installed
