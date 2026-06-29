# TO run command Core engine

import subprocess


def execute_command(command):
    result = subprocess.run(command,capture_output =True,text = True,shell = True)
    return result.stdout, result.stderr, result.returncode