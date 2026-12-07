
#!/usr/bin/python3
"""Fabric script that automates web_static deployment."""

from fabric.api import env

# Import functions from the previous scripts
do_pack = __import__('1-pack_web_static').do_pack
do_deploy = __import__('2-do_deploy_web_static').do_deploy

# Web servers
env.hosts = ['<IP web-01>', '<IP web-02>']


def deploy():
    """Create and distribute an archive to web servers."""
    archive_path = do_pack()

    if not archive_path:
        return False

    return do_deploy(archive_path)

