import subprocess


def run_pylint(file_path):
    """
    Runs pylint on the given Python file and returns
    the score and full report.
    """

    try:
        result = subprocess.run(
            ["pylint", file_path],
            capture_output=True,
            text=True
        )

        output = result.stdout

        score = "Not Available"

        for line in output.splitlines():
            if "Your code has been rated at" in line:
                score = line.split("rated at")[1].strip()
                break

        return {
            "score": score,
            "report": output
        }

    except Exception as e:
        return {
            "score": "Error",
            "report": str(e)
        }