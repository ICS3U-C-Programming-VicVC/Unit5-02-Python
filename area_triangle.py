#!/usr/bin/env python3
# Created By: Victor Victor-Calixte
# Date: 12/01/26
# This program calculates the area of a triangle

import constants


def calc_area(base, height):

    # Calculating the area
    area = (base * height) / 2

    # Displaying the area
    print(constants.AREA_MSG.format(area))


def main():
    # Getting needed info
    base_str = input(constants.BASE_INPT_MSG)
    height_str = input(constants.HEIGHT_INPT_MSG)

    try:
        # Converting the inputs to decimal numbers
        base = float(base_str)
        height = float(height_str)

        # Validating the converted inputs
        if base < 0 or height < 0:
            print(constants.ERR_MSG.format(base, height))

        else:
            # Calling the calculation function
            calc_area(base, height)

    except:
        print(constants.ERR_MSG.format(base_str, height_str))


if __name__ == "__main__":
    main()
