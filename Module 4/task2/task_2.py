from pathlib import Path

cat_info = Path("task2/cats_file.txt")

def get_cats_info(path):
    cats_list = []
    try:
        with open(path, "r") as fh:
            cats_date = fh.readlines()
            
            for date in cats_date:
                id, name, age = date.strip().split(",")
                cats_dict = {
                    "id": id,
                    "name": name,
                    "age": age
                }
                cats_list.append(cats_dict)
    except Exception as e:
        print(e)        
    return cats_list       
               
if __name__ == "__main__":
    print(get_cats_info(cat_info))