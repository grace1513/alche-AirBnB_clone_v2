#!/usr/bin/python3
"""Distributes an archive to web servers."""

from fabric.api import env, run, put, settings
import os

env.hosts = ['<44.211.218.59>', '<44.203.58.183>']


def do_deploy(archive_path):
    """Deploy an archive to the web servers."""
    if not os.path.isfile(archive_path):
        return False

    filename = os.path.basename(archive_path)
    folder_name = filename.replace('.tgz', '')
    release_path = '/data/web_static/releases/{}/'.format(
        folder_name
    )
    archive_remote = '/tmp/{}'.format(filename)

    try:
        with settings(warn_only=True):
            # Upload archive
            put(archive_path, archive_remote)

            # Create release directory
            result = run('mkdir -p {}'.format(release_path))
            if result.failed:
                return False

            # Extract archive
            result = run(
                'tar -xzf {} -C {}'.format(
                    archive_remote, release_path
                )
            )
            if result.failed:
                return False

            # Remove uploaded archive
            result = run('rm {}'.format(archive_remote))
            if result.failed:
                return False

            # Move web_static contents into release directory
            result = run(
                'mv {}web_static/* {}'.format(
                    release_path, release_path
                )
            )
            if result.failed:
                return False

            # Remove the nested web_static directory
            result = run(
                'rm -rf {}web_static'.format(release_path)
            )
            if result.failed:
                return False

            # Remove old symbolic link
            result = run('rm -rf /data/web_static/current')
            if result.failed:
                return False

            # Create new symbolic link
            result = run(
                'ln -s {} /data/web_static/current'.format(
                    release_path
                )
            )
            if result.failed:
                return False

        print('New version deployed!')
        return True

    except Exception:
        return False

