from core.utils import run
import os
from tqdm import tqdm
from core.utils import run

OUTPUT = "output"


def scanners():

    steps = [
        "dalfox",
        "dirsearch",
        "nuclei",
        "sqlmap",
        "takeover"
    ]

    for step in tqdm(steps):

        if step == "dalfox":

            params = f"{OUTPUT}/params.txt"

            if os.path.exists(params) and os.path.getsize(params) > 0:

                run(f"dalfox file {params} --skip-bav -o {OUTPUT}/xss.txt")

            else:

                print("[-] No parameters found. Skipping Dalfox")


        if step == "dirsearch":

            alive = f"{OUTPUT}/alive.txt"

            if os.path.exists(alive):

                run(f"dirsearch -l {alive} -o {OUTPUT}/dirsearch.txt")

            else:

                print("[-] alive.txt missing. Skipping Dirsearch")


        if step == "nuclei":

            alive = f"{OUTPUT}/alive.txt"

            if os.path.exists(alive):

                run(f"nuclei -l {alive} -o {OUTPUT}/nuclei.txt")

            else:

                print("[-] alive.txt missing. Skipping Nuclei")


        if step == "sqlmap":

            params = f"{OUTPUT}/params.txt"

            if os.path.exists(params) and os.path.getsize(params) > 0:

                run(
                    f"sqlmap -m {params} --batch --level 2 --risk 1 --output-dir={OUTPUT}/sqlmap"
                )

            else:

                print("[-] No parameters found. Skipping SQLMap")


        if step == "takeover":

            subs = f"{OUTPUT}/subdomains.txt"

            if os.path.exists(subs):

                run(f"subzy run --targets {subs} > {OUTPUT}/takeover.txt")

            else:

                print("[-] subdomains.txt missing. Skipping Subdomain Takeover")
