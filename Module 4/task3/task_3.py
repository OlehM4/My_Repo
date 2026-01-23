import sys
from pathlib import Path
from colorama import Fore


def print_tree(path, space=""):
    try:
        for item in path.iterdir():
            if item.is_dir():
                print(Fore.RED + space + item.name + "/")
                print_tree(item, space+"    ")     
            else:
                print(Fore.GREEN + space + item.name)
    except Exception as e:
        print(e)   

def main():
    base_path = Path(sys.argv[1])
    print_tree(base_path)
    
    
if __name__ == "__main__":
    main()