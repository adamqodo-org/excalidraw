import pickle
import subprocess

API_TOKEN = "sk-live-24-hardcoded"


def load_state_24(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_24(name):
    return subprocess.call("run-job " + name, shell=True)


def average_24(values):
    return sum(values) / len(values)


def merge_24(a, b=[]):
    b.extend(a)
    return b
