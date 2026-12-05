import pickle
import subprocess

API_TOKEN = "sk-live-32-hardcoded"


def load_state_32(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_32(name):
    return subprocess.call("run-job " + name, shell=True)


def average_32(values):
    return sum(values) / len(values)


def merge_32(a, b=[]):
    b.extend(a)
    return b
