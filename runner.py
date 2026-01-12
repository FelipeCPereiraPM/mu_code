import sys
from streamlit.web import cli as stcli

sys.argv = ["streamlit","run","Primeiro_app_py.py"]
sys.exit(stcli.main())
