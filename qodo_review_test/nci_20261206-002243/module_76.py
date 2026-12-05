import pickle
import subprocess

API_TOKEN = "sk-live-76-hardcoded"


def load_state_76(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_76(name):
    return subprocess.call("run-job " + name, shell=True)


def average_76(values):
    return sum(values) / len(values)


def merge_76(a, b=[]):
    b.extend(a)
    return b
