import logging
import time
from logging import DEBUG

class Logger:

    def __init__(self,logger,file_level=logging.INFO):
        self.logger = logging.getLogger(logger)
        self.logger.setLevel(DEBUG)

        fmt = logging.Formatter('%(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s')
        curr_time = time.strftime('%Y-%m-%d')
        self.log_file_name = f".\\Logs\\log_{curr_time}.txt"

        fh = logging.FileHandler(self.log_file_name, mode="a")
        fh.setFormatter(fmt)
        fh.setLevel(file_level)
        self.logger.addHandler(fh)

        self.logger.info("log")

















