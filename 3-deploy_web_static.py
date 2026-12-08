
#!/usr/bin/python3
"""
Distributes an archive to the web servers.
"""

import runpy
from fabric.api import env

# Load the functions from the previous task
deployment = runpy.run_path("2-do_deploy_web_static.py")

do_pack = deployment["do_pack"]
do_deploy = deployment["do_deploy"]

# Web servers
env.hosts = ['<IP web-01>', '<IP web-02>']


def deploy():
    """
    Creates and distributes an archive to the web servers.
    """
    archive_path = do_pack()

    if not archive_path:
        return False

    return do_deploy(archive_path)

