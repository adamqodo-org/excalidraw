import pickle
import subprocess

API_TOKEN = "sk-live-72-hardcoded"


def load_state_72(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_72(name):
    return subprocess.call("run-job " + name, shell=True)


def average_72(values):
    return sum(values) / len(values)


def merge_72(a, b=[]):
    b.extend(a)
    return b
