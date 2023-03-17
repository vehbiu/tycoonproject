with open("Data/names.txt", "r") as f:
    data: list = f.read().splitlines()

out = []
for line in data:
    if line in out: 
        print(f"Duplicate: {line}")
        continue
    out.append(line)

with open("names.txt", "w") as f:
    f.write("\n".join(out))



# import utils
# from _thread import start_new_thread

# def run():
#     while True:
#         try:
#             with open("names.txt", "a") as f:
#                 f.write(utils.get_name() + "\n")
#             print("wrote")
#         except Exception:
#             print("Error!")


# if __name__ == "__main__":
#     for _ in range(5_000):
#         start_new_thread(run, ())
#     run()
