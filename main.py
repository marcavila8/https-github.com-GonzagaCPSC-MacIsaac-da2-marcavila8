import utils

CANDIDATE_FILES = ["fitbit_data.csv", "fitbit_data_3-8_9-16.csv"]


def choose_existing_file():
    for name in CANDIDATE_FILES:
        try:
            f = open(name, "r", encoding="utf-8")
            f.close()
            return name
        except FileNotFoundError:
            pass
    return None


def print_stats(label, nums):
    smallest, largest = utils.min_max(nums)
    print("\nStats for:", label)
    print("Count:", len(nums))
    print(f"Mean: {utils.mean(nums):.2f}")
    print(f"Std Dev (sample): {utils.stdev_sample(nums):.2f}")
    print(f"Median: {utils.median(nums):.2f}")
    print(f"Smallest: {smallest:.2f}")
    print(f"Largest: {largest:.2f}")


def main():
    filename = choose_existing_file()
    if filename is None:
        print("Could not find fitbit_data.csv or fitbit_data_3-8_9-16.csv in this folder.")
        return

    header, data = utils.read_data(filename)

    print("Loaded:", filename)
    print("\nColumns:")
    for h in header:
        print("-", h)

    while True:
        col_name = input("\nEnter column name (or quit): ").strip()
        if col_name.lower() == "quit":
            break

        col = utils.get_column(header, col_name, data)
        if col is None:
            print("Column not found.")
            continue

        nums = utils.to_numeric_list(col)
        if len(nums) == 0:
            print("No numeric data in that column.")
            continue

        # show the exact header label (not whatever user typed)
        actual_label = None
        target = col_name.lower()
        for h in header:
            if h.lower() == target:
                actual_label = h
                break
        if actual_label is None:
            actual_label = col_name

        print_stats(actual_label, nums)


if __name__ == "__main__":
    main()
