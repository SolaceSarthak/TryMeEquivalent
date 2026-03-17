"""
Build script to create the standalone .exe using PyInstaller.
Run: python build_exe.py
"""
import subprocess
import sys
import os
import shutil


def find_solace_paths():
    """Find the Solace package and native library paths."""
    import solace
    import solace.messaging

    solace_pkg = os.path.dirname(solace.__file__)
    solace_lib = os.path.join(os.path.dirname(solace.messaging.__file__), "lib", "win-amd64")

    return solace_pkg, solace_lib


def build():
    solace_pkg, solace_lib = find_solace_paths()

    print(f"Solace package: {solace_pkg}")
    print(f"Solace native libs: {solace_lib}")
    print()

    # PyInstaller command
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onedir",                         # Create a directory with all files
        "--name", "solace-pubsub-cli",      # Name of the executable
        "--distpath", "dist3",              # Output directory
        "--console",                        # CLI app, needs console
        "--noconfirm",                      # Overwrite output without asking

        # Include the entire solace package (it has native binaries)
        "--collect-all", "solace",

        # Include the native DLLs explicitly
        "--add-binary", f"{solace_lib}\\libsolclient.dll;solace/messaging/lib/win-amd64",
        "--add-binary", f"{solace_lib}\\libcrypto-3.dll;solace/messaging/lib/win-amd64",
        "--add-binary", f"{solace_lib}\\libssl-3.dll;solace/messaging/lib/win-amd64",

        # Include config file
        "--add-data", "config/config.yaml;config",

        # Hidden imports that PyInstaller might miss
        "--hidden-import", "solace.messaging",
        "--hidden-import", "solace.messaging.messaging_service",
        "--hidden-import", "solace.messaging.resources.topic",
        "--hidden-import", "solace.messaging.resources.queue",
        "--hidden-import", "solace.messaging.resources.topic_subscription",
        "--hidden-import", "solace.messaging.publisher.persistent_message_publisher",
        "--hidden-import", "solace.messaging.receiver.persistent_message_receiver",
        "--hidden-import", "solace.messaging.receiver.direct_message_receiver",
        "--hidden-import", "yaml",

        # Entry point
        "run.py",
    ]

    print("Running PyInstaller...")
    print(f"  Command: {' '.join(cmd)}\n")

    result = subprocess.run(cmd, cwd=os.path.dirname(os.path.abspath(__file__)))

    if result.returncode == 0:
        dist_dir = os.path.join("dist3", "solace-pubsub-cli")

        # Copy config.yaml next to the exe so users can edit it
        config_dest = os.path.join(dist_dir, "config")
        os.makedirs(config_dest, exist_ok=True)
        shutil.copy2("config/config.yaml", os.path.join(config_dest, "config.yaml"))

        print("\n" + "=" * 60)
        print("BUILD SUCCESSFUL!")
        print("=" * 60)
        print(f"\nExecutable created at: {os.path.abspath(dist_dir)}")
        print(f"\nContents:")
        print(f"  solace-pubsub-cli/")
        print(f"    solace-pubsub-cli.exe    <- Run this")
        print(f"    config/")
        print(f"      config.yaml     <- Edit connection settings here")
        print(f"\nUsage:")
        print(f'  solace-pubsub-cli.exe --mode pub --topic csv/messages/ingest --message "Hello"')
        print(f'  solace-pubsub-cli.exe --mode pub --queue sarthak_queue --message "Hello"')
        print(f'  solace-pubsub-cli.exe --mode sub --queue sarthak_queue')
        print(f"\nTo distribute: ZIP the entire 'solace-pubsub-cli' folder and share it.")
    else:
        print("\nBUILD FAILED! Check the output above for errors.")
        sys.exit(1)


if __name__ == "__main__":
    build()
