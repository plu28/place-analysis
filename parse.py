import csv
import argparse
from datetime import datetime
from collections import defaultdict
from time import perf_counter_ns

def main(): 

    start = perf_counter_ns()
    # Parsing args
    parser = argparse.ArgumentParser(
                        prog='parse.py',
                        description='Parse r/place 2022 data by dates and hours',
                        epilog=None)

    # 2022-04-01 12 2022-04-02 18
    parser.add_argument('start_date')
    parser.add_argument('start_hour')
    parser.add_argument('end_date')
    parser.add_argument('end_hour')

    args = parser.parse_args()

    datetime_start = parse_ts(f'{args.start_date}-{args.start_hour}') 

    datetime_end = parse_ts(f'{args.end_date}-{args.end_hour}')

    # Make sure start is before end
    if (datetime_start > datetime_end): 
        raise ValueError("Start date must be before end date")

    # Dictionary of pixels
    pix_dict = defaultdict(int)
    coord_dict = defaultdict(int)
    with open('2022_place_canvas_history.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for i, row in enumerate(reader, start=1):
            if (i % 1000000 == 0):
                print(f"Finished up to row {i}")
            row_datetime = parse_ts(row['timestamp'])
            # Verify row timestamp is within bounds
            if (row_datetime >= datetime_start and row_datetime <= datetime_end):
                pix_dict[row['pixel_color']] += 1
                coord_dict[row['coordinate']] += 1

    # Print out the winners
    if (len(pix_dict)):
        most_placed_color = max(pix_dict.items(), key=lambda kv: kv[1])
        print(f"Most Placed Color: {most_placed_color[0]}, placed {most_placed_color[1]} times")
    if (len(coord_dict)):
        most_placed_coord = max(coord_dict.items(), key=lambda kv: kv[1])
        print(f"Most Placed Coord: {most_placed_coord[0]}, placed {most_placed_coord[1]} times")

    end = perf_counter_ns()
    print(f"Execution time: {(end - start) /  1000000} ms")
def parse_ts(s: str) -> datetime:
    for fmt in (
        "%Y-%m-%d %H:%M:%S.%f %Z",
        "%Y-%m-%d %H:%M:%S %Z",
        "%Y-%m-%d-%H",
    ):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            pass
    raise ValueError(f"Unrecognized timestamp: {s}")

if __name__ == "__main__":
    main()
