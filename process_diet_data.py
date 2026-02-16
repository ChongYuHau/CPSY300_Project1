import os 

import io 

import json 

import pandas as pd 

from azure.storage.blob import BlobServiceClient 

 

def process_nutritional_data_from_azurite(): 

    """ 

    Simulates an Azure Function that reads from Blob Storage, 

    processes data, and writes to a NoSQL store. 

    """ 

     

    # 1. Configuration: Standard Azurite Connection String 

    connect_str = ( 

        "DefaultEndpointsProtocol=http;" 

        "AccountName=devstoreaccount1;" 

        "AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;" 

        "BlobEndpoint=http://127.0.0.1:10000/devstoreaccount1;" 

    ) 

     

    # 2. Setup Client & Container info 

    container_name = 'diet-data'  

    blob_name = 'All_Diets.csv' 

     

    try: 

        print(f"Connecting to Azurite and fetching {blob_name}...") 

        blob_service_client = BlobServiceClient.from_connection_string(connect_str) 

        container_client = blob_service_client.get_container_client(container_name) 

        blob_client = container_client.get_blob_client(blob_name) 

 

        # 3. Download blob content directly to a memory stream (simulating serverless) 

        stream = blob_client.download_blob().readall() 

        df = pd.read_csv(io.BytesIO(stream)) 

 

        # 4. Data Transformation: Calculate averages per Diet Type 

        print("Calculating nutritional averages...") 

        # Note: Ensure the column names match your CSV exactly 

        avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean() 

 

        # 5. Persist to Simulated NoSQL (JSON File) 

        output_dir = 'simulated_nosql' 

        if not os.path.exists(output_dir): 

            os.makedirs(output_dir) 

 

        # Convert dataframe to a list of records for JSON storage 

        result = avg_macros.reset_index().to_dict(orient='records') 

        output_file = os.path.join(output_dir, 'results.json') 

         

        with open(output_file, 'w') as f: 

            json.dump(result, f, indent=4) 

 

        return f"Success! Processed {len(df)} rows. Results saved to {output_file}" 

 

    except Exception as e: 

        return f"Error encountered during processing: {str(e)}" 

 

if __name__ == "__main__": 

    # This allows the script to be run manually or triggered by the watcher 

    print(process_nutritional_data_from_azurite())