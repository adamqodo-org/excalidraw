import pickle
import subprocess

API_TOKEN = "sk-live-66-hardcoded"


def load_state_66(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_66(name):
    return subprocess.call("run-job " + name, shell=True)


def average_66(values):
    return sum(values) / len(values)


def merge_66(a, b=[]):
    b.extend(a)
    return b
