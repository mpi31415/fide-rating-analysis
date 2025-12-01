import pandas as pd
import os

TARGET_SIZE_MB=50

def split_with_pandas(input_file, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    #1. Rough estimation: How many rows fit in 50MB
    # We read small sample of the raw file to calculate average bytes per line.
    print(f"Analyzing {input_file}")
    with open(input_file, 'r', encoding='utf-8') as f:
        # Read first 1000 lines to estimate average row length
        sample_lines = [f.readline() for _ in range(1000)]
        # Filter empty lines
        sample_lines = [line for line in sample_lines if line]
    total_sample_bytes = sum(len(line.encode('utf-8')) for line in sample_lines)
    avg_bytes_per_row = total_sample_bytes/len(sample_lines)
    target_bytes = TARGET_SIZE_MB*1024*1024
    chunk_size_rows=int(target_bytes/avg_bytes_per_row)
    reader = pd.read_csv(input_file, chunksize=chunk_size_rows)
    base_name = os.path.splitext(os.path.basename(input_file))[0]
    
    for i,chunk in enumerate(reader):
        output_file = os.path.join(output_dir, f"{base_name}_part_{i+1:03d}.csv")
        chunk.to_csv(output_file, index=False)
        size_mb=os.path.getsize(output_file)/(1024*1024)
        print(f"Created:{os.path.basename(output_file)}(~{size_mb:.2f} MB)")
    print("Finished.")
if __name__=="__main__":
    split_with_pandas("./data/ratings_2020.csv","./data/ratings_2020/" )
    split_with_pandas("./data/ratings_2019.csv", "./data/ratings_2019/")
    