# API Test Project

A small Python API testing project built with `pytest` and `requests`. It tests public endpoints and provides a reusable request wrapper that logs request details, response details, and elapsed time.

## Project Structure

```text
API_Test/
├── pytest.ini                 # pytest configuration and logging/report settings
├── requirements.txt           # Python dependencies
├── reports/                   # generated HTML test reports
├── tests/
│   ├── conftest.py            # shared pytest fixture
│   └── test_GET.py            # GET request tests
└── wrapper/
    ├── __init__.py            # makes wrapper a Python package
    └── request_wrapper.py     # reusable HTTP request wrapper
```

## Prerequisites

- Python 3.10 or newer
- Windows, macOS, or Linux

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Running Tests

Run the complete test suite:

```powershell
pytest
```

Run a specific test file:

```powershell
pytest tests/test_GET.py
```

Run tests without the live log output:

```powershell
pytest tests/test_GET.py --no-header
```

## HTML Report

The pytest configuration generates a self-contained HTML report at:

```text
reports/report.html
```

Open the file in a browser after a test run.

## Request Wrapper

`RequestWrapper` supports both direct requests and a persistent `requests.Session`:

```python
from wrapper.request_wrapper import RequestWrapper

wrapper = RequestWrapper()
response = wrapper.send_request(
    "https://jsonplaceholder.typicode.com/posts/1",
    method="GET",
)

print(response.status_code)
print(response.json())
```

### Session Request

```python
response = wrapper.send_request_with_session(
    "https://jsonplaceholder.typicode.com/posts/1",
    method="GET",
)
```

For every response, the wrapper logs:

- HTTP method and URL
- Request headers
- Request body, when present
- Response status code
- Response headers
- Response body
- Requests elapsed time

## Logging

Logging is configured in `pytest.ini`. Live logs include milliseconds:

```text
18:48:44.634 [INFO] Before test-------
18:48:44.930 [INFO] >>> REQUEST: GET https://example.com
18:48:44.932 [INFO] <<< RESPONSE: 200
18:48:45.407 [INFO] After test-------
```

A session-scoped fixture logs setup and teardown messages before and after the test session.

## Dependencies

- `requests` — sends HTTP requests
- `pytest` — test framework
- `pytest-html` — generates HTML test reports

TODOs:
- Add test runner (test runner config file)
- Change reporting of html (create subproject) and generate xml files
- Looping method and multiple request clients scenarios (low prio)
- Test data file
