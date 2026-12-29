def main():
    blocks = int(input("Enter number of study blocks: "))
    minutes_per_block = int(input("Enter minutes per block: "))

    total = total_minutes(blocks, minutes_per_block)
    hours = hours_part(total)
    remainder = remainder_minutes(total)

    print("Total study time: ", end="")
    print(f"{total} minutes ({hours}h {remainder}m)")


def total_minutes(blocks, minutes_per_block):
    return blocks * minutes_per_block


def hours_part(minutes):
    return minutes // 60


def remainder_minutes(minutes):
    return minutes % 60


main()