import os
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
csv_folder=os.path.join(BASE_DIR,'raw_data')
os.makedirs(csv_folder,exist_ok=True)
project_name = 'your-gcp-project-id'
dataset_name = 'Bronze_dataset_Brazilian_ecommerce'