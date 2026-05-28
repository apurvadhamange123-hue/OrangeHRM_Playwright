import os
import shutil
import time
from datetime import datetime

def backup_directory(source_folder, backup_folder):
    try:
        # create backup folder if not exists
        if not os.path.exists(backup_folder):
            os.makedirs(backup_folder)

        # create timestamp for unique backup name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_name = f"backup_{timestamp}.zip"
        backup_path = os.path.join(backup_folder, backup_name)

        # create zip backup
        shutil.make_archive(backup_path.replace(".zip", ""), 'zip', source_folder)

        print("✅ Backup Successful!")
        print("Backup saved at:", backup_path)

        return True

    except Exception as e:
        print("❌ Backup Failed!")
        print("Error:", str(e))
        return False


# ---------------- MAIN ----------------

if __name__ == "__main__":
    source = input("Enter folder path to backup: ")
    destination = input("Enter backup destination folder: ")

    print("\nStarting backup process...\n")
    result = backup_directory(source, destination)

    if result:
        print("\n📊 REPORT: SUCCESS")
    else:
        print("\n📊 REPORT: FAILURE")