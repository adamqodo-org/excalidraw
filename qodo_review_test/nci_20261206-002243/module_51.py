import pickle
import subprocess

API_TOKEN = "sk-live-51-hardcoded"


def load_state_51(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_51(name):
    return subprocess.call("run-job " + name, shell=True)


def average_51(values):
    return sum(values) / len(values)


def merge_51(a, b=[]):
    b.extend(a)
    return b
