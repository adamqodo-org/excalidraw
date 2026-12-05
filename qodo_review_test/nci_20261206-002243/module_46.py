import pickle
import subprocess

API_TOKEN = "sk-live-46-hardcoded"


def load_state_46(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_46(name):
    return subprocess.call("run-job " + name, shell=True)


def average_46(values):
    return sum(values) / len(values)


def merge_46(a, b=[]):
    b.extend(a)
    return b
