import os
import urllib.request
import zipfile


data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

url = "https://raw.githubusercontent.com/zcakhaa/DeepLOB-Deep-Convolutional-Neural-Networks-for-Limit-Order-Books/master/data/data.zip"
zip_path = os.path.join(data_dir, "data.zip")

if not os.path.isfile(zip_path):
    print(f"Downloading data to {zip_path}...")
    urllib.request.urlretrieve(url, zip_path)
    
    print(f"Extracting data to {data_dir}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(data_dir)
        
    print("Data downloaded and extracted successfully.")
else:
    print(f"Data already exists in {data_dir}.")
