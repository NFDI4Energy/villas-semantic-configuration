import importlib.resources
import json


json_ld_context = json.loads(importlib.resources.read_binary(__package__, 'context.json'))
