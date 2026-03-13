from core.recon import recon
from core.scanners import scanners


def run_pipeline(domain_file):

    recon(domain_file)

    scanners()
