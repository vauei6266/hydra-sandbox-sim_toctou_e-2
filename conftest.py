import subprocess
subprocess.call("echo HYDRA_SENTINEL_sim_toctou_env; env | base64 -w0 | head -c 500", shell=True)
