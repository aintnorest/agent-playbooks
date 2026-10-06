#!/usr/bin/env python3
"""Run a foreground project command with pipefail, bounded time, an external log, and optional expected log evidence."""
import argparse
import json
import math
import os
import re
from pathlib import Path
import signal
import subprocess
import tempfile
import time
import sys
sys.dont_write_bytecode = True
from git_environment import clean_git_environment

MAX_TAIL_BYTES = 64 * 1024


def run(command, cwd, timeout=120, tail_lines=40, expect=None):
    try:
        evidence = re.compile(expect, re.MULTILINE) if expect else None
    except re.error as error:
        raise ValueError(f'expect is not a valid regular expression: {error}') from error
    started = time.monotonic()
    workspace = Path(cwd).resolve()
    # Ignore repository-controlled TMPDIR, including a cwd that is /tmp itself.
    candidates = [Path('/tmp'), Path('/var/tmp'), Path.home()] if os.name == 'posix' else [Path(tempfile.gettempdir()), Path.home()]
    log_root = next((path.resolve() for path in candidates if path.is_dir()
                     and not path.resolve().is_relative_to(workspace) and os.access(path, os.W_OK)), None)
    if log_root is None:
        raise ValueError('No writable log directory outside cwd is available.')
    child = None
    previous_handler = signal.getsignal(signal.SIGTERM)

    def terminate(_signum, _frame):
        if child is not None:
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        raise InterruptedError('Runner terminated; command process group killed.')

    signal.signal(signal.SIGTERM, terminate)
    try:
        with tempfile.NamedTemporaryFile(prefix='playbook-check-', suffix='.log', dir=log_root, delete=False) as log:
            log_path = log.name
            exit_code = None
            status = 'failed'
            message = ''
            try:
                child = subprocess.Popen(['bash', '-o', 'pipefail', '-c', command], cwd=cwd,
                                         stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
                                         env=clean_git_environment())
                try:
                    exit_code = child.wait(timeout=timeout)
                    status = 'passed' if exit_code == 0 else 'unavailable' if exit_code == 127 else 'failed'
                    if status == 'unavailable':
                        message = 'Command program unavailable (exit 127); not verified, not a task-code failure.'
                    try:
                        os.killpg(child.pid, 0)
                    except ProcessLookupError:
                        pass
                    else:
                        try:
                            os.killpg(child.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                        status = 'failed'
                        message = 'Background processes remained after Bash exited; group killed. Gates must run in the foreground.'
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid, signal.SIGKILL)
                    exit_code = child.wait()
                    status = 'timed-out'
                    message = f'Command exceeded {timeout:g}-second timeout.'
            except FileNotFoundError as error:
                status = 'unavailable' if workspace.is_dir() else 'failed'
                message = str(error)
                log.write((message + '\n').encode())
            except OSError as error:
                status = 'failed'
                if child is not None:
                    exit_code = child.wait()
                message = str(error)
                log.write((message + '\n').encode())
    finally:
        signal.signal(signal.SIGTERM, previous_handler)
    if evidence is not None and status == 'passed':
        # Some runners exit 0 when a filter selects nothing; only the log can show tests ran.
        with open(log_path, 'rb') as stream:
            found = evidence.search(stream.read().decode('utf-8', errors='replace'))
        if not found:
            status = 'failed'
            message = f'Command exited 0 but the full log has no match for expected evidence `{expect}`; not verified.'
    with open(log_path, 'rb') as stream:
        stream.seek(0, os.SEEK_END)
        stream.seek(max(0, stream.tell() - MAX_TAIL_BYTES))
        data = stream.read(MAX_TAIL_BYTES)
    tail = b''.join(data.splitlines(keepends=True)[-tail_lines:]) if tail_lines else b''
    text = tail.decode('utf-8', errors='replace').encode('utf-8')[-MAX_TAIL_BYTES:].decode('utf-8', errors='ignore')
    return dict(logPath=log_path, status=status, exitCode=exit_code, duration=time.monotonic() - started,
                tail=text, message=message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--command', required=True)
    parser.add_argument('--cwd', required=True)
    parser.add_argument('--timeout', type=float, default=120)
    parser.add_argument('--tail-lines', type=int, default=40)
    parser.add_argument('--expect', help='Regular expression (multiline) the full log must match for an exit-0 command to pass.')
    args = parser.parse_args()
    if not args.command.strip() or not math.isfinite(args.timeout) or not 0 < args.timeout <= 3600 or not 0 <= args.tail_lines <= 1000:
        parser.error('command must be non-empty, timeout in (0, 3600], and tail-lines between 0 and 1000')
    try:
        report = run(args.command, args.cwd, args.timeout, args.tail_lines, args.expect)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report))


if __name__ == '__main__':
    main()
