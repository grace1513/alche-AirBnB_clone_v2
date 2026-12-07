
#!/usr/bin/python3
"""Automates packing and deployment of web_static."""

from fabric.api import env
import importlib.util


env.hosts = ['<IP web-01>', '<IP web-02>']


def load_module(name, path):
    """Load a Python module from a file path."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pack_module = load_module(
    "pack_web_static", "1-pack_web_static.py"
)

deploy_module = load_module(
    "do_deploy_web_static", "2-do_deploy_web_static.py"
)


def deploy():
    """Create and distribute an archive to web servers."""
    archive_path = pack_module.do_pack()

    if not archive_path:
        return False

    return deploy_module.do_deploy(archive_path)

