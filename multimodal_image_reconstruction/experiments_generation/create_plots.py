import os
import sys
import importlib.util
import matplotlib.pyplot as plt


def run_all(root_folder, out_folder):
    """
    Loop through all categories of root_folder,
    import code.py from each, and call GENERATE().
    """
    root_folder = os.path.abspath(root_folder)
    i = 0

    if not os.path.isdir(root_folder):
        print(f"Error: '{root_folder}' is not a valid directory.")
        sys.exit(1)

    categories = [f for f in os.scandir(root_folder) if f.is_dir()]

    if not categories:
        print("No categories found.")
        return

    print(f"Found {len(categories)} subfolder(s) in '{root_folder}'\n")

    for entry in categories:
        levels = [f for f in os.scandir(entry) if f.is_dir()]
        for level in levels:
            experiments = [f for f in os.scandir(level) if f.is_dir()]
            save_folder_name = (
                (out_folder) + "/" + str(entry.name) + "/" + str(level.name) + "/"
            )
            os.makedirs(save_folder_name, exist_ok=True)
            i = 0
            for exp in experiments:
                script_path = os.path.join(exp.path, "code.py")

                if not os.path.isfile(script_path):
                    print(f"[SKIP] '{entry.name}' — no code.py found")
                    continue

                print(f"[RUN] '{entry.name}/code.py'")
                i = i + 1
                try:
                    # Dynamically load the module from the file path
                    spec = importlib.util.spec_from_file_location("code", script_path)
                    module = importlib.util.module_from_spec(spec)

                    # Add the subfolder to sys.path so relative imports inside code.py work
                    sys.path.insert(0, entry.path)
                    spec.loader.exec_module(module)

                    # Call the GENERATE function
                    if not hasattr(module, "GENERATE"):
                        print(f"  [ERROR] No GENERATE function found in {script_path}")
                        continue

                    result = module.GENERATE()

                    plt.savefig(save_folder_name + str(exp.name) + ".jpeg")
                    plt.savefig(exp.path + "/" + str(exp.name) + ".jpeg")

                except Exception as e:
                    print(f"  [ERROR] Failed to run GENERATE() in '{entry.name}': {e}")

                finally:
                    # Clean up sys.path after each run
                    if entry.path in sys.path:
                        sys.path.remove(entry.path)


if __name__ == "__main__":
    # Pass the root folder as a command-line argument, or default to current directory
    folder = "resources_data/"
    out_folder = "resources"
    if not folder:
        print("Please specify input folder")
    if not out_folder:
        print("Please specify output folder")
    if folder and out_folder:
        run_all(folder, out_folder)
