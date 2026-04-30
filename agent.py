import time
from app.main import add, subtract

def run_agent():
    while True:
        print("Agent Calculator Running...")
        print("Add:", add(10, 5))
        print("Subtract:", subtract(10, 5))
        time.sleep(5)

if __name__ == "__main__":
    run_agent()
