
import json
from utils.data_manager import DataManager
def test_missing_file_defaults(tmp_path): assert DataManager(tmp_path/"missing.json").load([])==[]
def test_save_load(tmp_path):
    dm=DataManager(tmp_path/"x.json"); dm.save([{"a":1}]); assert dm.load()==[{"a":1}]
def test_corrupt_json_safe(tmp_path):
    p=tmp_path/"bad.json"; p.write_text("{bad")
    assert DataManager(p).load([])==[]
