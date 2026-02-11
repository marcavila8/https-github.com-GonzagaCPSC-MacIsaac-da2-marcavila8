import math


def read_data(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip() != ""]

    header = lines[0].split(",")
    data = []
    for line in lines[1:]:
        data.append(line.split(","))

    return header, data


def display_table(header, data, max_rows=25):
    print("\t".join(header))
    for row in data[:max_rows]:
        print("\t".join(row))


def get_column(header, col_name, data):
    col_name = col_name.lower()
    index = -1
    for i in range(len(header)):
        if header[i].lower() == col_name:
            index = i
            break

    if index == -1:
        return None

    col = []
    for row in data:
        if index < len(row):
            col.append(row[index])
        else:
            col.append("")
    return col


def to_numeric_list(col):
    nums = []
    for val in col:
        try:
            nums.append(float(val))
        except:
            pass
    return nums


def mean(nums):
    return sum(nums) / len(nums)


def median(nums):
    nums = sorted(nums)
    n = len(nums)
    mid = n // 2
    if n % 2 == 1:
        return nums[mid]
    return (nums[mid - 1] + nums[mid]) / 2


def min_max(nums):
    return min(nums), max(nums)


def stdev_sample(nums):
    m = mean(nums)
    total = 0
    for x in nums:
        total += (x - m) ** 2
    return math.sqrt(total / (len(nums) - 1))


# ---------------- BONUS FUNCTION ----------------
def slice_column(date_col, col, start_date, end_date):
    result = []
    for i in range(len(date_col)):
        if start_date <= date_col[i] and date_col[i] < end_date:
            result.append(col[i])
    return result

