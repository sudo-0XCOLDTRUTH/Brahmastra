import subprocess


def run(cmd):

    print(f"[+] Running: {cmd}")

    process = subprocess.run(
        cmd,
        shell=True
    )

    return process.returncode
