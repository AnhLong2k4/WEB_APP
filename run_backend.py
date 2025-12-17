#!/usr/bin/env python
import subprocess
import sys
import os

os.chdir(r'd:\LUU_MOI_THU\App\backend')
subprocess.run([sys.executable, '-m', 'uvicorn', 'server:app', '--reload', '--host', '0.0.0.0', '--port', '8000'])
