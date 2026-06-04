import json
import os
import glob
import sys

def strip_base64(obj):
    """
    Recursively traverse dictionaries and lists, replacing any string
    that starts with 'data:image/' with '<BASE64_IMAGE_REMOVED>'.
    """
    if isinstance(obj, dict):
        new_obj = {}
        for k, v in obj.items():
            if isinstance(v, str) and v.startswith("data:image/"):
                new_obj[k] = "<BASE64_IMAGE_REMOVED>"
            else:
                new_obj[k] = strip_base64(v)
        return new_obj
    elif isinstance(obj, list):
        return [strip_base64(item) for item in obj]
    else:
        return obj

def main():
    # Target results and weird_results directories
    base_dirs = ["results", "results_withrequests", "weird_results", "test_results", "resources_data"]
    
    filepaths = []
    for d in base_dirs:
        if os.path.exists(d):
            # Matches player_1.requests.json, player_2.requests.json, requests.json
            paths = glob.glob(os.path.join(d, "**", "*requests.json"), recursive=True)
            filepaths.extend(paths)
                
    # Remove duplicates
    filepaths = list(set(filepaths))
    
    if not filepaths:
        print("No requests.json files found.")
        return
        
    print(f"Found {len(filepaths)} requests.json files. Processing...")
    
    processed_count = 0
    for filepath in filepaths:
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            # Create a stripped version
            stripped_data = strip_base64(data)
            
            # Write it back to the file
            with open(filepath, 'w') as f:
                json.dump(stripped_data, f, indent=2)
                
            processed_count += 1
            if processed_count % 100 == 0:
                print(f"Processed {processed_count}/{len(filepaths)} files...")
        except Exception as e:
            print(f"Error processing {filepath}: {e}")
            
    print(f"Done! Successfully processed {processed_count} files.")

if __name__ == "__main__":
    main()
