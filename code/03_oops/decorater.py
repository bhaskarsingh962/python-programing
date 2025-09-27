import time
from datetime import datetime

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        print(f"Start Time: {start_time.strftime('%H:%M:%S')}")
        
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        
        end_time = datetime.now()
        print(f"End Time:   {end_time.strftime('%H:%M:%S')}")
        print(f"{func.__name__} ran in {end-start:.5f} seconds")
        
        return result
    return wrapper


@timer
def slow_function():
    time.sleep(2)
    print("Done!")

slow_function()
