### Complete Python `subprocess` function, class and constant reference

Python's `subprocess` module contains functions, classes, exceptions, constants, and helper attributes. Your list covers the main execution interfaces, but there are more.

Below is a broader reference, grouped by responsibility.

### 1\. Execution functions

| Function                  | Main responsibility                                          |
| ------------------------- | ------------------------------------------------------------ |
| subprocess.run()          | Execute a command and wait for completion.                   |
| subprocess.Popen()        | Create and manage a process.                                 |
| subprocess.call()         | Execute a command and return its exit status.                |
| subprocess.check_call()   | Execute and raise an exception if it fails.                  |
| subprocess.check_output() | Execute and capture standard output.                         |
| subprocess.list2cmdline() | Convert an argument list into a Windows command-line string. |

### 2\. Process management methods

These belong to the `Popen` class, not directly to the module.

| Method              | Main responsibility                               |
| ------------------- | ------------------------------------------------- |
| Popen.poll()        | Check whether a process has finished.             |
| Popen.wait()        | Wait for a process to finish.                     |
| Popen.communicate() | Exchange input/output and wait for completion.    |
| Popen.send_signal() | Send a signal to a process.                       |
| Popen.terminate()   | Request process termination.                      |
| Popen.kill()        | Force process termination.                        |
| Popen.__enter__()   | Enter a process context manager.                  |
| Popen.__exit__()    | Exit the context manager and clean up.            |
| Popen.__iter__()    | Iterate over the process's output when supported. |

### 3\. Classes and exceptions

| Class                         | Main responsibility                                         |
| ----------------------------- | ----------------------------------------------------------- |
| subprocess.Popen              | Represents a running or started process.                    |
| subprocess.CompletedProcess   | Represents a completed process and its results.             |
| subprocess.TimeoutExpired     | Represents a process timeout.                               |
| subprocess.CalledProcessError | Represents a command failure detected by checked execution. |

### 4\. Stream and execution constants

| Constant                        | Main responsibility                         |
| ------------------------------- | ------------------------------------------- |
| subprocess.PIPE                 | Create a pipe for process communication.    |
| subprocess.DEVNULL              | Redirect a stream to the null device.       |
| subprocess.STDOUT               | Redirect standard error to standard output. |
| subprocess.INVALID_HANDLE_VALUE | Windows-specific invalid handle value.      |

### 5\. Additional public helper functions

| Function                     | Main responsibility                                               |
| ---------------------------- | ----------------------------------------------------------------- |
| subprocess.getoutput()       | Execute a command through a shell and return its combined output. |
| subprocess.getstatusoutput() | Execute a shell command and return its exit status and output.    |
| subprocess.list2cmdline()    | Format arguments as a Windows command-line string.                |

Example:

```python
import subprocess

output = subprocess.getoutput("pwd")
print(output)
```

```python
status, output = subprocess.getstatusoutput("whoami")

print(status)
print(output)
```

### 6\. Additional exception classes

| Exception                     | Main responsibility                                 |
| ----------------------------- | --------------------------------------------------- |
| subprocess.SubprocessError    | Base exception for subprocess-related errors.       |
| subprocess.CalledProcessError | Indicates a command failed under checked execution. |
| subprocess.TimeoutExpired     | Indicates a command exceeded its timeout.           |

`CalledProcessError` and `TimeoutExpired` are subclasses of `SubprocessError`.

### 7\. CompletedProcess attributes and methods

`CompletedProcess` represents a command that has already finished.

| Attribute/method                    | Main responsibility                                |
| ----------------------------------- | -------------------------------------------------- |
| CompletedProcess.args               | Stores the command and its arguments.              |
| CompletedProcess.returncode         | Stores the exit status.                            |
| CompletedProcess.stdout             | Stores captured standard output.                   |
| CompletedProcess.stderr             | Stores captured standard error.                    |
| CompletedProcess.check_returncode() | Raises an exception if the exit status is nonzero. |

Example:

```python
import subprocess

result = subprocess.run(
    ["whoami"],
    capture_output=True,
    text=True
)

print(result.args)
print(result.returncode)
print(result.stdout)

result.check_returncode()
```

### 8\. Popen process attributes

These are attributes, not functions.

| Attribute                | Main responsibility                            |
| ------------------------ | ---------------------------------------------- |
| Popen.args               | Command used to start the process.             |
| Popen.pid                | Process identification number.                 |
| Popen.returncode         | Process exit status, or None if still running. |
| Popen.stdin              | Standard input stream.                         |
| Popen.stdout             | Standard output stream.                        |
| Popen.stderr             | Standard error stream.                         |
| Popen.encoding           | Text encoding when text mode is used.          |
| Popen.errors             | Text decoding/encoding error handling setting. |
| Popen.text_mode          | Indicates whether text mode is enabled.        |
| Popen.universal_newlines | Compatibility alias for text mode.             |

### 9\. Windows-specific constants and classes

These are available on Windows; they are not universal Linux subprocess features.

| Name                         | Main responsibility                                        |
| ---------------------------- | ---------------------------------------------------------- |
| STARTUPINFO                  | Configures Windows process startup information.            |
| STARTF_USESHOWWINDOW         | Uses the specified window display setting.                 |
| STARTF_USESTDHANDLES         | Uses specified standard handles.                           |
| SW_HIDE                      | Hides a Windows application window.                        |
| CREATE_NEW_CONSOLE           | Creates a new console.                                     |
| CREATE_NEW_PROCESS_GROUP     | Creates a new process group.                               |
| DETACHED_PROCESS             | Starts a process detached from the parent console.         |
| CREATE_NO_WINDOW             | Starts a console process without a console window.         |
| ABOVE_NORMAL_PRIORITY_CLASS  | Sets above-normal process priority.                        |
| BELOW_NORMAL_PRIORITY_CLASS  | Sets below-normal process priority.                        |
| HIGH_PRIORITY_CLASS          | Sets high process priority.                                |
| IDLE_PRIORITY_CLASS          | Sets idle process priority.                                |
| NORMAL_PRIORITY_CLASS        | Sets normal process priority.                              |
| REALTIME_PRIORITY_CLASS      | Sets real-time process priority.                           |
| CREATE_DEFAULT_ERROR_MODE    | Uses the default error mode.                               |
| CREATE_BREAKAWAY_FROM_JOB    | Allows a process to break away from a job, when permitted. |
| EXTENDED_STARTUPINFO_PRESENT | Uses extended startup information.                         |

Some additional Windows constants and handle values are also exposed depending on the Python version.

### 10\. Additional `Popen` constructor parameters

These are parameters accepted when creating a process, rather than separate functions.

| Parameter          | Main responsibility                                                 |
| ------------------ | ------------------------------------------------------------------- |
| args               | Specifies the command.                                              |
| bufsize            | Controls pipe buffering.                                            |
| executable         | Specifies the executable to launch.                                 |
| stdin              | Configures standard input.                                          |
| stdout             | Configures standard output.                                         |
| stderr             | Configures standard error.                                          |
| preexec_fn         | Runs a function in the child process before execution (POSIX only). |
| close_fds          | Controls inherited file descriptor closure.                         |
| shell              | Enables shell-based execution.                                      |
| cwd                | Sets the working directory.                                         |
| env                | Sets environment variables.                                         |
| universal_newlines | Enables text mode (legacy name).                                    |
| startupinfo        | Configures Windows startup information.                             |
| creationflags      | Configures Windows process creation flags.                          |
| restore_signals    | Restores certain signals to default behavior.                       |
| start_new_session  | Starts a new session (POSIX).                                       |
| pass_fds           | Passes selected file descriptors (POSIX).                           |
| group              | Sets the process group (POSIX).                                     |
| extra_groups       | Sets supplementary groups (POSIX).                                  |
| user               | Sets the process user (POSIX).                                      |
| umask              | Sets the process file-creation mask (POSIX).                        |
| encoding           | Specifies text encoding.                                            |
| errors             | Specifies text encoding error handling.                             |
| text               | Enables text mode.                                                  |
| pipesize           | Configures pipe buffer size where supported.                        |
| process_group      | Sets the process group (POSIX).                                     |

These parameters are documented in the [Popen constructor reference](https://docs.python.org/3/library/subprocess.html?highlight=call&utm_source=chatgpt.com).

### 11\. Important corrections and distinctions

* `Popen` is a class, not an ordinary function.

* `PIPE`, `STDOUT`, and `DEVNULL` are constants.

* `wait()`, `poll()`, and `communicate()` are methods of `Popen`.

* `check_returncode()` belongs to `CompletedProcess`.

* `list2cmdline()` is primarily a Windows helper.

* `getoutput()` and `getstatusoutput()` execute through a shell, so treat them carefully with untrusted input.

For Linux and Ubuntu: Focus on the cross-platform functions, POSIX process controls, and stream handling. Windows-only constants are useful to recognize but are not needed for your Ubuntu workflows.

The official reference is the [complete Python subprocess documentation](https://docs.python.org/3/library/subprocess.html?highlight=process&utm_source=chatgpt.com).

This covers the principal documented public API. It is not a list of every internal implementation detail or private attribute.
