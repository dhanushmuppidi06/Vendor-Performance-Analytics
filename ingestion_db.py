def load_raw_data():
    """Load the six required raw CSV files into SQLite."""
    start = time.time()

    required_files = [
        'begin_inventory.csv',
        'end_inventory.csv',
        'purchases.csv',
        'purchase_prices.csv',
        'sales.csv',
        'vendor_invoice.csv'
    ]

    for file in required_files:
        file_path = os.path.join('data', file)

        if not os.path.exists(file_path):
            raise FileNotFoundError(
                f"Required dataset file not found: {file_path}"
            )

        df = pd.read_csv(file_path)
        logging.info(f'Ingesting {file} into database')
        ingest_db(df, file[:-4], engine)

    end = time.time()
    total_time = (end - start) / 60

    logging.info('--------------Ingestion Complete------------')
    logging.info(f'Total Time Taken: {total_time} minutes')