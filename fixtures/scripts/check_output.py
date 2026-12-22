"""Check one ordinary fixture run for CTest, including Windows Application errors."""
import argparse
import subprocess

from isolated_process import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--program", required=True)
    parser.add_argument("--argument")
    parser.add_argument("--working-directory")
    parser.add_argument("--expected", required=True)
    args = parser.parse_args()
    command = [args.program]
    if args.argument is not None:
        command.append(args.argument)
    result = run(command, cwd=args.working_directory, timeout=10,
                 stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if (result.returncode or result.stderr or
            result.stdout.replace(b"\r\n", b"\n") != (args.expected + "\n").encode("ascii")):
        raise SystemExit(f"Unexpected result: {result}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        raise SystemExit(str(error)) from error
