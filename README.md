# Decorix

**Decorix** is a Python library designed to simplify function execution management through decorators.

It provides reusable hooks, exception handling, retry mechanisms, validation, and user session management.

## Features

- **Before Hooks:** Execute custom functions before the decorated function.
- **After Hooks:** Execute custom functions after successful execution and access the return value.
- **Finally Hooks:** Execute custom functions regardless of whether the decorated function succeeds or raises an exception.
- **Exception Handler:** Capture exception details and pass them to registered handler functions.
- **Retry:** Automatically retry failed function executions with configurable delays and backoff.
- **Validate:** Validate multiple conditions before executing a function, with customizable exception or callback handling.
- **User Management:** Handle user registration, login, logout, and password changes.
- **Reusable Decorators:** Register and reuse callbacks through named keys.
- **Metadata Preservation:** Preserve decorated function metadata using `functools.wraps`.

## Requirements

- Python 3.10 or newer
- Werkzeug (required by the user management module)

## Installation

Decorix is currently under development. Until its package configuration is finalized, use it from the source repository.

```bash
git clone https://github.com/matin-ghadiriyan/Decorix.git
cd Decorix
```

Install the runtime dependency:

```bash
pip install werkzeug
```

## Usage

### Initialize Decorix

```python
from src import Decorix

app = Decorix()
```

## Hooks

Decorix provides four hook mechanisms: `Before`, `After`, `Finally`, and `Handler`.

### 1. Before Hook

Executes registered callbacks before the decorated function.

```python
app.before().register(
    start=lambda: print("Starting execution...")
)

@app.before().before("start")
def worker():
    print("Working...")

worker()
```

### 2. After Hook

Executes registered callbacks after successful function execution.

The callback receives the original function's return value.

```python
app.after().register(
    result=lambda value: print("Result:", value)
)

@app.after().after("result")
def worker():
    return "Task completed"

worker()
```

### 3. Finally Hook

Executes registered callbacks when the decorated function finishes, whether it succeeds or raises an exception.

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

### 4. Exception Handler

The Handler mechanism captures exceptions and passes their information to a registered callback.

```python
app.handler().register(
    error=lambda error, message, traceback, exception: print(
        f"Error: {error}",
        f"Message: {message}",
        f"Traceback: {traceback}",
        f"Exception: {exception}",
        sep="\n"
    )
)

@app.handler().handler("error")
def worker():
    return 12 + "hello"

worker()
```

The callback receives four arguments:

| Argument | Description |
|---|---|
| `error` | Exception class name. |
| `message` | Exception message. |
| `traceback` | Full traceback as a string. |
| `exception` | Original exception object. |

**Note:** The current Handler implementation processes the exception through the registered callback and does not re-raise it.

## Combining Hooks

Different hooks can be applied to the same function.

```python
app.before().register(
    start=lambda: print("Before execution")
)

app.after().register(
    result=lambda value: print("Result:", value)
)

app._finally().register(
    finish=lambda: print("Execution finished")
)

@app.before().before("start")
@app.after().after("result")
@app._finally()._finally("finish")
def worker():
    print("Working...")
    return "Completed"

worker()
```

For a successful execution, the lifecycle is:

```text
Before
  |
Original Function
  |
After
  |
Finally
```

If the original function raises an exception, the After callback is not executed, but the Finally callback still runs.

## Retry

The `Retry` class provides automatic retry functionality for functions that raise specified exceptions.

```python
from src.decorators.control import Retry

retry = Retry()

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

### Retry Parameters

| Parameter | Description | Default |
|---|---|---|
| `delay` | Initial waiting time between attempts. | `2` |
| `times` | Maximum total number of attempts, including the first execution. | `3` |
| `exception` | Exception types that trigger another attempt. | `(Exception,)` |
| `backoff` | Amount added to the waiting time after each failed attempt. | `1` |
| `max_delay` | Maximum waiting time between attempts. | `3` |

You can also configure retry options for individual decorators:

```python
@retry.retry(
    delay=1,
    times=5,
    exception=(ConnectionError, TimeoutError),
    backoff=2,
    max_delay=10
)
def request():
    ...
```

## Validate Decorator

The `validate` decorator checks multiple conditions before executing a function.

Conditions are evaluated in the order they are registered. If a condition returns a falsy value, validation stops and the specified error handler is executed.

### Usage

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
    return "Welcome to your dashboard!"


print(dashboard())
```

### Error Handling

The `error` argument accepts either an exception class or a callback function.

**1. Using an Exception**

If a condition fails, the specified exception is raised.

```python
@app.validate(
    error=ValueError,
    is_logged_in=lambda: False
)
def dashboard():
    return "Welcome!"
```

Example exception:

```text
ValueError: The is_logged_in is False
```

**2. Using a Callback**

If a condition fails, the callback is called with three arguments:

| Argument | Description |
|---|---|
| `name` | Name of the failed condition. |
| `function` | The condition function. |
| `result` | The returned value of the condition. |

```python
def handle_error(name, function, result):
    print(f"{name} is {result}")


@app.validate(
    error=handle_error,
    is_logged_in=lambda: False
)
def dashboard():
    return "Welcome!"
```

Output:

```text
is_logged_in is False
```

### Behavior

- Conditions are executed without arguments.
- Conditions are evaluated in registration order.
- The first falsy result stops further validation.
- If an exception class is provided, it is raised when validation fails.
- If a callback is provided, it receives the failed condition's name, function, and result.
- If all conditions pass, the decorated function executes normally.

## User Management

Decorix includes a user management mechanism supporting registration, login, logout, and password changes.

### User Registration

```python
class Account(app.Model):
    def __init__(self, username, password):
        super().__init__(username, password)


@app.user().register
def register():
    return Account("matin", "password123")


register()
```

### Login

```python
app.user().login("matin", "password123")
```

### Login Protection

The `is_logging` decorator checks whether a user is logged in.

```python
@app.user().is_logging("matin")
def dashboard():
    print("Welcome!")


dashboard()
```

### Password Change

```python
app.user().change_password(
    username="matin",
    old_password="password123",
    new_password="new_password"
)
```

### Logout

Register a callback to execute when the user logs out:

```python
@app.user().register_logout
def logout_callback():
    print("User logged out successfully")
```

Then log out:

```python
app.user().logout("matin")
```

## Testing

Decorix uses Python's built-in `unittest` framework.

Run the test suite from the project root:

```bash
python -m unittest test.run -v
```

The tests currently cover:

- Hook execution
- Exception handling
- User management operations
- Retry behavior
- Validate success and failure scenarios

## Project Status

**Development Status: Alpha**

Decorix is actively being developed. Its API and features may change in future releases.

## License

License information will be added when the project license is established.