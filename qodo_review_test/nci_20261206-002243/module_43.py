import pickle
import subprocess

API_TOKEN = "sk-live-43-hardcoded"


def load_state_43(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_43(name):
    return subprocess.call("run-job " + name, shell=True)


def average_43(values):
    return sum(values) / len(values)


def merge_43(a, b=[]):
    b.extend(a)
    return b
