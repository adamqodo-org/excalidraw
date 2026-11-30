def divide(a, b):
    return a / b  # no zero-check


def fetch(data):
    try:
        return data['key']
    except:  # bare except
        return None

# second commit 1796041015: supersedes the running review
