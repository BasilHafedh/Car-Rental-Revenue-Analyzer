'''
Name : Basil Hafedh AL-Khanjari
Sec : 6
ID : 152078
================Design==================
porpuse : a program that reads the car information, generates random integer rental days for each car ,
compute the revenue per car and categorize the revenue based on the average revenue

Input : cars.txt

Output : log.txt



'''
from random import randint
#========================readData======================
## Reads car names and costs from the input file.
#@ filename
#@ cars, costs
def readData(filename):
    """
    Reads car names and costs from the input file.
    File format per line: Car Name;Cost
    Returns:
        cars: list of car names
        costs: list of integers (cost per day)
    """
    cars = []
    costs = []
    try:
        f = open(filename, 'r')  # no encoding specified
    except Exception as e:
        print("Could not open file:", filename, "-", str(e))
        return cars, costs

    for raw in f:
        line = raw.strip()
        if not line:
            continue
        parts = line.split(';')
        if len(parts) != 2:
            print("Skipping invalid line:", line, "- expected 'Name;Cost'")
            continue
        name = parts[0].strip()
        cost_str = parts[1].strip()
        try:
            cost = int(cost_str)
        except Exception:
            print("Skipping line with invalid cost:", line)
            continue
        cars.append(name)
        costs.append(cost)

    f.close()
    if len(cars) == 0:
        print("No valid data found in", filename)
    return cars, costs


def generateDays(n):
    """
    Generates rental days for each car as integers in [1, 30],
    using a loop (no list comprehension).
    """
    days = []
    i = 0
    while i < n:
        d = randint(1, 30)
        days.append(d)
        i += 1
    return days


def computeRevenue(costs, days):
    """
    Computes revenue per car = cost_per_day * days,
    using a loop (no list comprehension).
    If lengths differ, returns an empty list and prints a message.
    """
    revenues = []
    if len(costs) != len(days):
        print("Costs and days length differ. Cannot compute revenues.")
        return revenues

    i = 0
    while i < len(costs):
        revenues.append(costs[i] * days[i])
        i += 1
    return revenues


def categorize(revenues):
    """
    Categorizes each revenue as 'high' if >= average revenue, else 'low'.
    Uses loops only.
    """
    categories = []
    if len(revenues) == 0:
        return categories

    total = 0
    i = 0
    while i < len(revenues):
        total += revenues[i]
        i += 1

    avg = total / float(len(revenues))

    i = 0
    while i < len(revenues):
        if revenues[i] >= avg:
            categories.append('high')
        else:
            categories.append('low')
        i += 1
    return categories


def logInfo(cars, days, revenues, categories, filename):
    total_revenue = 0
    i = 0
    while i < len(revenues):
        total_revenue += revenues[i]
        i += 1

    # Column widths
    car_w = 22
    days_w = 6
    rev_w = 8
    cat_w = 8

    # Header line length (approximate)
    line_len = car_w + days_w + rev_w + cat_w + 3

    try:
        out = open(filename, 'w')  # no encoding specified
    except Exception as e:
        print("Could not open output file:", filename, "-", str(e))
        return

    out.write("Car Rental Report\n")
    out.write("-" * line_len + "\n")
    # Header
    out.write("%-22s%6s %8s %8s\n" % ("Car", "Days", "Revenue", "Category"))
    out.write("-" * line_len + "\n")

    i = 0
    while i < len(cars):
        # Row formatting without braces
        out.write("%-22s%6d %8d %8s\n" % (cars[i], days[i], revenues[i], categories[i]))
        i += 1

    out.write("-" * line_len + "\n")
    out.write("Total Revenue: " + str(total_revenue) + "\n")

    out.close()


def main():
    input_file = 'cars.txt'
    output_file = 'log.txt'

    cars, costs = readData(input_file)
    days = generateDays(len(cars))
    revenues = computeRevenue(costs, days)
    if len(revenues) == 0:
        print("No revenues computed. Exiting.")
        return
    categories = categorize(revenues)
    logInfo(cars, days, revenues, categories, output_file)


# start
main()
