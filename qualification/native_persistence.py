"""Save and reopen a native file in the same qualification CAD process.

Forge currently has no public reopen method. Keep the two small native
adapters here, separate from model source and geometric verification.
"""


def reopen(backend, forge, cad, path):
    """Save via Forge, restore into the engine workspace, and reopen without a rebuild."""
    from shutil import copyfile
    from cbf.backends import Command

    forge.save(path)
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError(f"Native save produced no file: {path}")
    if cad == "solidcraft":
        from pathlib import Path
        from cbf.backends.solidcraft.builder import call

        session = backend._open()
        native_path = Path(backend._folder.name, path.name)
        copyfile(path, native_path)
        backend.clear()
        call(session, Command("file.open", {"path": str(native_path)}))
    elif cad == "mitcad":
        from cbf.backends.mitcad.design import Design

        connection = backend._connection
        copyfile(path, connection.workspace / path.name)
        previous = backend.design.document
        # Open the saved file first; then close the original document. The
        # replacement uses the same process, but has a new document identity.
        opened = connection.tool("document_open", path=path.name)
        document = opened["document"]
        if document == previous:
            raise ValueError("Opening the saved file did not create a new document")
        backend.design.tool("document_close", discard=True)
        backend._use(Design(connection, document))
    else:
        raise ValueError(f"Unknown CAD backend: {cad}")
