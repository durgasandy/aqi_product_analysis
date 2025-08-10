import pandas as pd
from sqlalchemy import create_engine

# Define your connection URL (change values as needed)
db_user = 'postgres'
db_password = ''
db_host = 'localhost'
db_port = '5432'
db_name = 'resume_challenge'

# Create SQLAlchemy engine
engine = create_engine(f'postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')

# List of CSVs and corresponding table names
csv_table_map = {
    '/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/aqi.csv': 'aqi',
    '/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/idsp.csv': 'idsp',
    '/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/population_projection.csv': 'population_projection',
    '/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/vahan.csv': 'vahan'
}

# Loop through each file and upload to DB
for csv_file, table_name in csv_table_map.items():
    df = pd.read_csv(csv_file,encoding='ISO-8859-1')
    print(f"Uploading {csv_file} to {table_name}...")

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists='replace',  # or 'append' if you want to keep old data
        index=False
    )

    print(f"✅ {table_name} uploaded successfully.")