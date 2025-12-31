# To find the bbox of pbf file, using the cmd tool osmium
# Ex: osmium fileinfo hanoi.pbf --extended
hanoi_bounds = [
    [105.0270996, 20.2769068],
    [106.7530801, 21.6373892]
]

def get_hanoi_bbox():
    return hanoi_bounds

def find_center_of_bbox(bounds):
    min_lon = bounds[0][0]
    min_lat = bounds[0][1]
    max_lon = bounds[1][0]
    max_lat = bounds[1][1]

    center = [
        (min_lon + max_lon) / 2,
        (min_lat + max_lat) / 2
    ]

    return center

if __name__ == "__main__":
    print(find_center_of_bbox(hanoi_bounds))
