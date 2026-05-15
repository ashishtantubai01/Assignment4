import subprocess
import json

commands = ["cd", "dir", "date /T", "fakecommand", "dir"]

# removing duplicate commands
commands = list(dict.fromkeys(commands))

final_result = []

for cmd in commands:

    try:
        output = subprocess.check_output(
            cmd,
            shell=True,
            stderr=subprocess.STDOUT,
            text=True
        )

        data = {
            cmd: {
                "output": output.strip(),
                "error": "",
                "status": "success"
            }
        }

    except subprocess.CalledProcessError as e:

        data = {
            cmd: {
                "output": "",
                "error": e.output.strip(),
                "status": "failed"
            }
        }

    final_result.append(data)

print(json.dumps(final_result, indent=4))