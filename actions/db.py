import os
import subprocess
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import shutil
import tempfile
from typing import Any, List

from pydantic import BaseModel

from rasa.nlu.utils import write_json_to_file
from rasa.shared.utils.io import read_json_file

ORIGIN_DB_PATH = "db"
CONTACTS = "contacts.json"

db_host = "localhost"
db_port = 3306
db_name = "ecs"
db_user_name = "root"
db_password = "laijie123"
url = f"mysql+pymysql://{db_user_name}:{db_password}@{db_host}:{db_port}/{db_name}?charset=utf8"

engine = create_engine(url)
SessionLocal = sessionmaker(bind=engine,autocommit=False,autoflush=False)

if __name__ == "__main__":
    def export_db_table_class(run=False):
        if not run:
            return
        output_path = "actions/db_table_class.py"

        cmd = ["python","-m","sqlacodegen",url]
        result = subprocess.run(cmd,capture_output=True,text=True,encoding="utf-8")
        with open(output_path,"w",encoding="utf-8") as f:
            f.write(result.stdout)
    
    export_db_table_class(True)
