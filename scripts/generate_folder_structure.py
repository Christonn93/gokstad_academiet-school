import os

def get_all_dirs(root_path='.'):
    """Get all directories as a flat list"""
    all_dirs = []
    for root, dirs, files in os.walk(root_path):
        # Filter out hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for dir_name in dirs:
            full_path = os.path.join(root, dir_name)
            all_dirs.append(full_path)
    return all_dirs


if __name__ == "__main__":
    directories = get_all_dirs('..')
    for dir_path in directories:
        print(dir_path)