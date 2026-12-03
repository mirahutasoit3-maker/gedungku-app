import os
import shutil

bind = "0.0.0.0:5000"
workers = 2
threads = 4  # agar probe tetap terjawab saat ada beban
accesslog = "-"


def on_starting(server):
    # kosongkan data metrics lama setiap container mulai
    d = os.environ.get("PROMETHEUS_MULTIPROC_DIR")
    if d:
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d, exist_ok=True)


def child_exit(server, worker):
    if os.environ.get("PROMETHEUS_MULTIPROC_DIR"):
        from prometheus_client import multiprocess
        multiprocess.mark_process_dead(worker.pid)
