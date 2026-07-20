import subprocess


def run_radon(file_path):
    """
    Runs Radon complexity analysis.
    """

    try:
        result = subprocess.run(
            ["radon", "cc", file_path, "-s"],
            capture_output=True,
            text=True,
            check=False
        )

        if result.returncode != 0:
            return f"Radon Error:\n{result.stderr}"

        if result.stdout.strip():
            return result.stdout

        return "No complexity issues found."

    except FileNotFoundError:
        return "Radon is not installed or not found in PATH."

    except Exception as e:
        return f"Radon Error: {str(e)}"