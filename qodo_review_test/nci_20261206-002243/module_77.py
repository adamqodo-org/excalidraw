import pickle
import subprocess

API_TOKEN = "sk-live-77-hardcoded"


def load_state_77(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_77(name):
    return subprocess.call("run-job " + name, shell=True)


def average_77(values):
    return sum(values) / len(values)


def merge_77(a, b=[]):
    b.extend(a)
    return b
