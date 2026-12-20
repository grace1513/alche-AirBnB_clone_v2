
#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static."""

from fabric.api import local
from datetime import datetime
import os


def do_pack():
    """Generate a .tgz archive from the web_static folder."""
    try:
        # Generate the archive filename using the current timestamp
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        archive_path = "versions/web_static_{}.tgz".format(timestamp)

        # Create the versions directory if it doesn't exist
        if not os.path.isdir("versions"):
            os.makedirs("versions")

        # Package the web_static folder
        print("Packing web_static to {}".format(archive_path))
        result = local(
            "tar -czvf {} web_static".format(archive_path)
        )

        # Return the archive path if successful
        if result.succeeded:
            return archive_path

        return None

    except Exception:
        return None

