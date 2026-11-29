import base64,os,subprocess,sys
from pathlib import Path
token=sys.stdin.buffer.read().strip().decode()
if not token: raise SystemExit('No session credential received')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_TRACE')}
env['GIT_CONFIG_COUNT']='1'
env['GIT_CONFIG_KEY_0']='http.https://github.com/.extraheader'
env['GIT_CONFIG_VALUE_0']='AUTHORIZATION: basic '+base64.b64encode(('x-access-token:'+token).encode()).decode()
r=subprocess.run(['git','-C',str(Path.home()/'work/toshiba-spaces-kb-20261029'),'push','origin','HEAD:main'],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
print(r.stdout.replace(token,'[REDACTED]'))
raise SystemExit(r.returncode)
