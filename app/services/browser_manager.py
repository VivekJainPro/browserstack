import random
import subprocess
import os 
import uuid
import requests
import websockets
import asyncio
import json
import json
import signal
import sys
import shutil
from app.models.schema import NavigateRequest

# def elevate_process(funct):
# # """
# # Decorator to elevate privileges of a function on windows systems, it will create a sub process with administration privileges when the wrapper detects there is not enough privileges.
# # """
#     def wrapper(*args, **kwargs):
#         import ctypes
#         import subprocess
#         validation = ctypes.windll.shell32.IsUserAnAdmin()
#         if validation == 1:
#             return funct(*args, **kwargs)
#         else:
#             ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
#     return wrapper



# chromee
class BrowserManager:
    def __init__(self):
        self.sessions = {}

    # @elevate_process
    def start_browser(self, request : NavigateRequest):
        
        try:
            session_id = str(uuid.uuid4())
            port = 6000
            # random.randInt(9000,10000)
            
            firefox = os.path.abspath("./firefox_profile")
            
            if request.browser == "chrome": 
                file_id = str(uuid.uuid4())
                user_data_dir = os.path.abspath(f"./{file_id}")
                sub_process = subprocess.Popen([
                    r"C:/Program Files/Google/Chrome/Application/chrome.exe",
                    # "--headless",
                    f"--remote-debuggin-port={port}",
                    "--disable-gpu",
                    f"--user-data-dir={user_data_dir}"
                    "--no-sandpox",
                    request.url
                ], stdout= subprocess.PIPE, stderr = subprocess.PIPE)
            else :
                file_id = str(uuid.uuid4())
                user_data_dir = os.path.abspath(f"./{file_id}")
                sub_process = subprocess.Popen([
                r"C:/Program Files/Mozilla Firefox/firefox.exe",
                # "--headless",
                f"--remote-debuggin-port={port}",
                "--disable-gpu",
                f"--user-data-dir={user_data_dir}"
                "--no-sandpox",
                request.url
            ], stdout= subprocess.PIPE, stderr = subprocess.PIPE)
            
            
            self.sessions[session_id] = {"sub_process": sub_process, "port": port, "file": user_data_dir, "url" : request.url, "browser": request.browser}
            print(session_id)
            return session_id
        except Exception as e:
            print(e)        
            return None
    
    def kill_browser(self,session_id: str):
        try:
            session = self.sessions.get(session_id)
            if not session:
                return False
            os.kill(session["sub_process"].pid , signal.SIGTERM)
            del self.sessions[session_id]
            return True
        except Exception as e:
            print(e)        
            return False
    
    async def cleanup(self,session_id: str):
        session =  self.sessions.get(session_id)
        if not session:
            return False
        
        subprocess = session["sub_process"]
        profile_dir= session["file"]
        
        if subprocess and subprocess.poll() is None:
            subprocess.terminate()
            subprocess.wait(timeout =5)
        
        if os.path.exists(f"./{profile_dir}"):
            print("deleted")
            shutil.rmtree(f"./{profile_dir}",ignore_errors= True)
            os.makedirs(f"./{profile_dir}",exist_ok=True)
    
    async def getURL(self,session_id: str):
        session =  self.sessions.get(session_id)
        if not session:
            return False
        
        return session["url"]
        
        
    
    