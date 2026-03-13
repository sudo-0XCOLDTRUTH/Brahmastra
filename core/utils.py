import subprocess


def run(cmd):

    print(f"[+] Running: {cmd}")

    try:

        process = subprocess.run(
            cmd,
            shell=True
        )

        return process.returncode

    except KeyboardInterrupt:

        print("\n[!] Scan interrupted by user\n")
        exit(0)
