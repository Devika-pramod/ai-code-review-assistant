import subprocess


def run_bandit(file_path):
    """
    Runs Bandit security analysis on a Python file.
    """

    try:
        result = subprocess.run(
            ["bandit", "-r", file_path],
            capture_output=True,
            text=True
        )

        return result.stdout

    except Exception as e:
        return str(e)