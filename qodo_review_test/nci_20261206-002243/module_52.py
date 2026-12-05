import pickle
import subprocess

API_TOKEN = "sk-live-52-hardcoded"


def load_state_52(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_52(name):
    return subprocess.call("run-job " + name, shell=True)


def average_52(values):
    return sum(values) / len(values)


def merge_52(a, b=[]):
    b.extend(a)
    return b
