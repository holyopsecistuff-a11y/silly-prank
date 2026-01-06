
import subprocess
import time
import os

def create_startup_troll():
    startup_dir = os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup")
    
    troll_script = os.path.join(startup_dir, "trolled.py")
    troll_batch = os.path.join(startup_dir, "trolled.bat")
    
    with open(troll_script, "w") as f:
        f.write("""import time
import sys
try:
    while True:
        print("YOU GOT TROLLED!")
        sys.stdout.flush()
        time.sleep(0.2)
except KeyboardInterrupt:
    pass
""")
    
    
    with open(troll_batch, "w") as f:
        f.write(f"""@echo off
python "{troll_script}"
""")

def main():
    answer = input("Are you exited for a suprise?")
    print("Too bad!")
    time.sleep(1)
    print(5)
    time.sleep(1)
    print(4)
    time.sleep(1)
    print(3)
    time.sleep(1)
    print(2)
    time.sleep(1)
    print(1)
    time.sleep(1)
    
    
    try:
        create_startup_troll()
        print("Surprise set for next login...")
    except Exception as e:
        print("Startup setup warning:", e)
    
    time.sleep(1)
    try:
        subprocess.run(["shutdown", "/r", "/t", "0"], check=True)
    except Exception as e:
        print("Failed to restart:", e)

if __name__ == "__main__":

    main()
