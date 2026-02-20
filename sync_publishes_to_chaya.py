import subprocess
import os

product_directory = 'V:/projects/laMer/lame05_holiday2026/assets/product' # Start from the current directory

for item in os.listdir(product_directory):
    full_path = product_directory + "/" + item
    if os.path.isdir(full_path):
        for sub_item in os.listdir(full_path):
             if sub_item == "publish":
                sub_item_path = full_path + "/" + sub_item
                subpath = product_directory.replace("V:/projects/laMer/lame05_holiday2026/assets/product", "hornet/products/" + item + "/" + sub_item)
                subprocess.run(["C:/Program Files/rclone/rclone.exe", "sync", sub_item_path, "chaya-sync:" + subpath, "-v"])
