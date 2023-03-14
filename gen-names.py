import utils
from _thread import start_new_thread

def run():
    while True:
        try:
            with open("names.txt", "a") as f:
                f.write(utils.get_name() + "\n")
            print("wrote")
        except Exception:
            print("Error!")


if __name__ == "__main__":
    for _ in range(5_000):
        start_new_thread(run, ())
    run()
