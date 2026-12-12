# Decorix

**Decorix** is a Python library that provides reusable decorators and tools for managing function execution.

It includes hooks, retry mechanisms, validation, asynchronous task queuing, execution timeouts, and rate limiting.

## Features

- **Before:** Run registered callbacks before a function executes.
- **After:** Run callbacks after successful execution and access the function's return value.
- **Finally:** Run callbacks whether the decorated function succeeds or raises an exception.
- **Handler:** Catch exceptions and pass their details to a registered callback.
- **Retry:** Retry function execution when specified exceptions occur, with configurable delays and backoff.
- **Validate:** Check conditions before executing a function.
- **Value:** Collect values from validation callbacks and pass them to the decorated function.
- **Queue:** Schedule function calls for execution in a background worker thread.
- **Timeout:** Limit how long the caller waits for a function's result.
- **RateLimit:** Restrict the number of function calls within a time window, with optional per-key limits.
- **User Management:** Provide user-related operations through the user manager.

## Requirements

- Python 3.10 or newer
- Werkzeug

## Installation

Clone the repository:

```bash
git clone https://github.com/matin-ghadiriyan/Decorix.git
cd Decorix
```

Install the dependency:

```bash
pip install Werkzeug
```

> Decorix is under active development. Its API and packaging configuration may change.

## Getting Started

Create a `Control` instance to access the execution-control decorators:

```python
from src.decorators.control import Control

control = Control()
```

The main `Decorix` class provides hooks, validation, value handling, and user management:

```python
from src import Decorix

app = Decorix()
```

## Hooks

Decorix provides four hook mechanisms.

### Before

Runs a registered callback before the decorated function.

```python
app.before().register(
    start=lambda: print("Starting...")
)

@app.before().before("start")
def worker():
    print("Working...")

worker()
```

### After

Runs a callback after successful execution. The callback receives the function's return value.

```python
app.after().register(
    result=lambda value: print("Result:", value)
)

@app.after().after("result")
def worker():
    return "Task completed"

worker()
```

### Finally

Runs a callback when the decorated function finishes, whether it succeeds or raises an exception.

```python
app._finally().register(
    finish=lambda: print("Execution finished")
)

@app._finally()._finally("finish")
def worker():
    print("Working...")
    return "Done"

worker()
```

### Handler

Catches exceptions and sends their information to a registered callback.

```python
def handle_error(**details):
    print("Type:", details["error"])
    print("Message:", details["message"])

app.handler().register(error=handle_error)

@app.handler().handler("error")
def worker():
    return 10 / 0

worker()
```

The handler receives these keyword arguments:

| Key | Description |
|---|---|
| `error` | Exception class name |
| `exception` | Original exception object |
| `message` | Exception message |
| `traceback` | Formatted traceback |

The current Handler implementation handles the exception through the callback and does not re-raise it.

## Retry

Retry a function when it raises one of the configured exception types.

```python
retry = control.retry()

@retry.retry(
    delay=1,
    times=3,
    exception=(ConnectionError,),
    backoff=2,
    max_delay=5
)
def connect():
    print("Connecting...")
    raise ConnectionError("Connection failed")

connect()
```

| Parameter | Description | Default |
|---|---|---:|
| `delay` | Initial delay between attempts | `2` |
| `times` | Maximum total attempts, including the first call | `3` |
| `exception` | Exception types that trigger a retry | `(Exception,)` |
| `backoff` | Amount added to the delay after a failed attempt | `1` |
| `max_delay` | Maximum delay between attempts | `3` |

## Validate

Run validation callbacks before executing a function. If a condition returns a falsy value, execution stops and the configured exception or callback is used.

```python
def is_logged_in():
    return True

def is_active():
    return True

@app.validate(
    error=ValueError,
    is_logged_in=is_logged_in,
    is_active=is_active
)
def dashboard():
    return "Welcome!"

print(dashboard())
```

A callback can be used instead of an exception class:

```python
def handle_validation_error(name, function, result):
    print(f"{name} failed: {result}")

@app.validate(
    error=handle_validation_error,
    is_logged_in=lambda: False
)
def dashboard():
    return "Welcome!"
```

## Value

The `value` decorator obtains values from callbacks and passes them to the decorated function as keyword arguments.

```python
@app.value(
    username=lambda: "matin",
    role=lambda: "admin"
)
def create_profile(username, role):
    return {
        "username": username,
        "role": role
    }

print(create_profile())
```

A falsy value triggers the configured error behavior. The default exception is `KeyIsNotInDictionary`.

## Queue

The Queue component schedules function calls for execution by a background worker thread.

```python
queue = control.queue()

@queue.put
def send_notification(username):
    print(f"Notification sent to {username}")

send_notification("matin")

# Wait until queued tasks have been processed.
queue.join()
```

`put` returns a wrapper that enqueues the function call. `join` waits for all currently queued tasks to finish.

## Timeout

Timeout limits how long the caller waits for a function's result.

```python
@control.timeout(seconds=2)
def fetch_data():
    # Perform an operation.
    return "Data received"

print(fetch_data())
```

If the timeout is reached, Decorix raises its custom `TimeoutError`.

**Important:** Python threads cannot be forcibly stopped safely. A timed-out function may continue running in its worker thread even after the caller receives the timeout exception.

## RateLimit

RateLimit restricts how many times a function can be called within a specified time period.

```python
limiter = control.limiter()

@limiter.limit(calls=5, period=10)
def get_data():
    return "Data"
```

The example permits up to five calls in a rolling ten-second window.

### Per-key rate limiting

Use `key` to maintain independent limits for different users or other identifiers.

```python
@limiter.limit(
    calls=2,
    period=10,
    key=lambda user_id: user_id
)
def get_profile(user_id):
    return {"user_id": user_id}
```

In this example, each `user_id` has its own call history. Reaching the limit for one user does not consume another user's quota.

If the limit is exceeded, Decorix raises `RateLimitError`.

## User Management

The `Decorix` application exposes user-related operations through `app.user()`.

```python
user_manager = app.user()
```

The user manager provides registration, login, logout, login-state checking, and password-change functionality. Refer to the current implementation for the exact method signatures.

## Testing

Run the test suite from the repository root:

```bash
python -m unittest test.run -v
```

Individual test modules can also be run with Python's module execution:

```bash
python -m test.limiter_test
```

## Project Status

**Development Status: Alpha**

Decorix is actively being developed. Features, APIs, and internal structures may change.

## License

A license has not yet been specified. Check the repository for updates before using or redistributing the project.