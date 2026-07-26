# DO NOT ADD ANY OTHER PACKAGES AND LIBRARIES


def create_image_array(file_name):
    """
    Create a function called create_image_array() which takes file_name 
    as an input variable and returns a list with the given width and height.
    """
    with open(file_name, "r") as file:
        width = int(file.readline())
        height = int(file.readline())

        numbers = []
        for row in range(height):
            pixels = []
            for column in range(width):
                r, g, b = file.readline().split(',')
                pixels.append([int(r), int(g), int(b)])
            numbers.append(pixels)
    return numbers

def xray_filter(numbers):
    """
    Create xray_filter() that takes a list and returns a new list.
    This new list includes updated r,g,b values that
    r_value = 255 - r_value
    g_value = 255 - g_value
    and b_value = 255 – b_value.
    """
    new_image = [] #new list for new rgb values
    for row in numbers:
        new_row = [] #new list for pixels values in row 
        for pixel in row:
            r, g, b = pixel
            new_pixel = [255 - r, 255 - g, 255 - b] #filter arithmetic
            new_row.append(new_pixel)
        new_image.append(new_row)
    return new_image


def adjust_r_g_b(numbers, r_ratio, g_ratio, b_ratio):
    """
    Create a function called adjust_r_g_b() that takes the image array and
    three float values that are multiplied to r,g, and b values accordingly.
    The adjusted value should be rounded to an integer.
    """
    ratio_image = []
    for row in numbers:
        ratio_row = []
        for pixel in row:
            r, g, b = pixel
            ratio_pixel = [round(r * r_ratio), 
                           round(g * g_ratio), 
                           round(b * b_ratio)]
            ratio_row.append(ratio_pixel)
        ratio_image.append(ratio_row)
    return ratio_image


def upside_down(numbers):
    """
    Create a function called upside_down() that takes a list and
    reverses the list.
    """
    flipped_image = []
    for row in reversed(numbers): # walk rows bottom-to-top
        flipped_image.append(row) #throw reverse walk into new list
    return flipped_image


def vertical_flip(numbers):
    """
    Create a function called vertical_flip() that
    takes a list and returns a list
    where values in each row are vertically flipped.
    """
    flipped_image = []
    for row in numbers: # keep row order the same (vs upside_down)
        flipped_row = []
        for pixel in reversed(row): # reverse the pixels within the row
            flipped_row.append(pixel) 
        flipped_image.append(flipped_row) # add reversed row into image 
    return flipped_image


def create_border(**kargs):
    """
    Add a border around the images with given
    red, green, blue and pixel values.
    Input parameters are given as arbitary keyword arguments
    including numbers, red, green, blue and pixel.
    "numbers" is a list of pixel values of the input image created
    by create_image_array().
    "red", "green", "blue" are indicating values for rgb values.
    The "pixel" number of [red, green, blue] value should be added
    at the beginning and end of each row.
    In addition, the returned list should have
    the "pixel" number of rows only consists
    with the given red, green, blue at the beginning and end of "numbers".
    """
    numbers = kargs['numbers'] # pull the values out of the keyword args
    red = kargs['red']
    green = kargs['green']
    blue = kargs['blue']
    pixel = kargs['pixel']

    full_width = len(numbers[0]) + 2 * pixel # width of row: original width + a border on each side

    def border_row():
        return [[red, green, blue] for _ in range(full_width)] # a whole row made only of colored pixels

    def side_border():
        return [[red, green, blue] for _ in range(pixel)] # the "pixel" border-colored pixels added to the left/right of a row

    bordered_image = []
    
    for _ in range(pixel): # top border
        bordered_image.append(border_row())

    
    for row in numbers: # border on both ends
        bordered_image.append(side_border() + row + side_border())

    for _ in range(pixel): # bottom border
        bordered_image.append(border_row())
    return bordered_image