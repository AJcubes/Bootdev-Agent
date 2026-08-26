from functions.get_files_info import get_files_info

if __name__ == "__main__":
    print("Result for current directory:\n" + "\n".join(
        [f"  {line}" for line in get_files_info("calculator", ".").split("\n")]))
    print("Result for 'pkg' directory:\n" + "\n".join(
        ["  " + line for line in get_files_info("calculator", "pkg").split("\n")]))
    print("Result for '/bin' directory:\n" + "\n".join(
        ["  " + line for line in get_files_info("calculator", "/bin").split("\n")]))
    print("Result for '../' directory:\n" + "\n".join(
        ["  " + line for line in get_files_info("calculator", "../").split("\n")]))
