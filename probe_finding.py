"""Temporary probe file: never merged."""
import subprocess
import sys


def run_user_command(cmd: str) -> str:
    # Runs a caller-supplied string through the shell.
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout


if __name__ == "__main__":
    print(run_user_command(sys.argv[1]))
