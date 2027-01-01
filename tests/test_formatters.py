import json
import unittest
from unittest.mock import MagicMock

from mwdblib import MWDBBlob, MWDBConfig, MWDBFile
from mwdblib.cli.formatters.json import JSONFormatter


class TestJSONFormatterDetailed(unittest.TestCase):
    def setUp(self):
        self.formatter = JSONFormatter()

    def test_format_file_detailed_loads_object_endpoint_data(self):
        file_id = "a" * 64
        full_data = {
            "id": file_id,
            "type": "file",
            "file_name": "sample.exe",
            "alt_names": ["sample.exe"],
            "file_size": 1234,
            "file_type": "PE32 executable",
            "md5": "d41d8cd98f00b204e9800998ecf8427e",
            "sha1": "da39a3ee5e6b4b0d3255bfef95601890afd80709",
            "sha256": file_id,
            "sha512": "b" * 128,
            "crc32": "00000000",
            "ssdeep": "3::",
            "upload_time": "2024-08-13T10:53:43",
            "tags": [{"tag": "test"}],
            "parents": [],
            "children": [],
        }
        api = MagicMock()
        api.get.return_value = full_data
        mwdb_file = MWDBFile(
            api,
            {
                "id": file_id,
                "type": "file",
                "upload_time": "2024-08-13T10:53:43",
                "tags": [{"tag": "test"}],
                "parents": [],
                "children": [],
            },
        )

        result = json.loads(self.formatter.format_file_detailed(mwdb_file))

        api.get.assert_called_once_with(f"file/{file_id}")
        self.assertEqual(result["file_name"], "sample.exe")
        self.assertEqual(result["md5"], full_data["md5"])

    def test_format_file_detailed_loads_list_endpoint_data(self):
        file_id = "a" * 64
        api = MagicMock()
        api.get.return_value = {
            "id": file_id,
            "type": "file",
            "file_name": "sample.exe",
            "parents": [{"id": "c" * 64, "type": "file"}],
            "children": [],
        }
        mwdb_file = MWDBFile(
            api,
            {
                "id": file_id,
                "type": "file",
                "file_name": "sample.exe",
            },
        )

        result = json.loads(self.formatter.format_file_detailed(mwdb_file))

        api.get.assert_called_once_with(f"file/{file_id}")
        self.assertEqual(result["parents"], [{"id": "c" * 64, "type": "file"}])

    def test_format_file_detailed_skips_load_when_already_loaded(self):
        file_id = "a" * 64
        api = MagicMock()
        mwdb_file = MWDBFile(
            api,
            {
                "id": file_id,
                "type": "file",
                "file_name": "sample.exe",
                "parents": [],
                "children": [],
            },
        )

        result = json.loads(self.formatter.format_file_detailed(mwdb_file))

        api.get.assert_not_called()
        self.assertEqual(result["file_name"], "sample.exe")

    def test_format_config_detailed_loads_object_endpoint_data(self):
        config_id = "b" * 64
        full_data = {
            "id": config_id,
            "type": "static_config",
            "family": "emotet",
            "config_type": "static",
            "cfg": {"c2": ["127.0.0.1"]},
            "upload_time": "2024-08-13T10:53:43",
            "tags": [],
            "parents": [],
            "children": [],
        }
        api = MagicMock()
        api.get.return_value = full_data
        mwdb_config = MWDBConfig(
            api,
            {
                "id": config_id,
                "type": "static_config",
                "upload_time": "2024-08-13T10:53:43",
                "tags": [],
                "parents": [],
                "children": [],
            },
        )

        result = json.loads(self.formatter.format_config_detailed(mwdb_config))

        api.get.assert_called_once_with(f"config/{config_id}")
        self.assertEqual(result["family"], "emotet")
        self.assertEqual(result["cfg"], {"c2": ["127.0.0.1"]})

    def test_format_config_detailed_loads_list_endpoint_data(self):
        config_id = "b" * 64
        api = MagicMock()
        api.get.return_value = {
            "id": config_id,
            "type": "static_config",
            "family": "emotet",
            "cfg": {"c2": ["127.0.0.1"]},
            "parents": [],
        }
        mwdb_config = MWDBConfig(
            api,
            {
                "id": config_id,
                "type": "static_config",
                "family": "emotet",
                "cfg": {"c2": ["127.0.0.1"]},
            },
        )

        result = json.loads(self.formatter.format_config_detailed(mwdb_config))

        api.get.assert_called_once_with(f"config/{config_id}")
        self.assertEqual(result["parents"], [])

    def test_format_config_detailed_skips_load_when_already_loaded(self):
        config_id = "b" * 64
        api = MagicMock()
        mwdb_config = MWDBConfig(
            api,
            {
                "id": config_id,
                "type": "static_config",
                "family": "emotet",
                "cfg": {"c2": ["127.0.0.1"]},
                "parents": [],
            },
        )

        result = json.loads(self.formatter.format_config_detailed(mwdb_config))

        api.get.assert_not_called()
        self.assertEqual(result["cfg"], {"c2": ["127.0.0.1"]})

    def test_format_blob_detailed_loads_object_endpoint_data(self):
        blob_id = "c" * 64
        full_data = {
            "id": blob_id,
            "type": "text_blob",
            "blob_name": "script.ps1",
            "blob_size": 42,
            "blob_type": "script",
            "content": "Write-Host 'hello'",
            "last_seen": "2024-08-13T10:53:43",
            "upload_time": "2024-08-13T10:53:43",
            "tags": [],
            "parents": [],
            "children": [],
        }
        api = MagicMock()
        api.get.return_value = full_data
        mwdb_blob = MWDBBlob(
            api,
            {
                "id": blob_id,
                "type": "text_blob",
                "upload_time": "2024-08-13T10:53:43",
                "tags": [],
                "parents": [],
                "children": [],
            },
        )

        result = json.loads(self.formatter.format_blob_detailed(mwdb_blob))

        api.get.assert_called_once_with(f"blob/{blob_id}")
        self.assertEqual(result["blob_name"], "script.ps1")
        self.assertEqual(result["content"], "Write-Host 'hello'")

    def test_format_blob_detailed_loads_list_endpoint_data(self):
        blob_id = "c" * 64
        api = MagicMock()
        api.get.return_value = {
            "id": blob_id,
            "type": "text_blob",
            "blob_name": "script.ps1",
            "parents": [],
        }
        mwdb_blob = MWDBBlob(
            api,
            {
                "id": blob_id,
                "type": "text_blob",
                "blob_name": "script.ps1",
            },
        )

        result = json.loads(self.formatter.format_blob_detailed(mwdb_blob))

        api.get.assert_called_once_with(f"blob/{blob_id}")
        self.assertEqual(result["parents"], [])

    def test_format_blob_detailed_skips_load_when_already_loaded(self):
        blob_id = "c" * 64
        api = MagicMock()
        mwdb_blob = MWDBBlob(
            api,
            {
                "id": blob_id,
                "type": "text_blob",
                "blob_name": "script.ps1",
                "parents": [],
            },
        )

        result = json.loads(self.formatter.format_blob_detailed(mwdb_blob))

        api.get.assert_not_called()
        self.assertEqual(result["blob_name"], "script.ps1")
