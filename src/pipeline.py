# pipeline.py
import logging
from extract import extract
from transform import transform
from load import load

def main():
    logging.info("<--------------------------------------the etl pipeline has began--------------------------------------------------->")

    load(transform(extract()))
    logging.info("pipeline finished")

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.FileHandler("pipeline.log"), logging.StreamHandler()])
    main()



    