import sys

SCALING_FACTOR = 0.3125
TRANSLATION_X_FACTOR = -0.025
TRANSLATION_Y_FACTOR = -0.15

def print_transformation(width, height):
    x_scale = width * SCALING_FACTOR
    y_scale = height * SCALING_FACTOR
    x_translation = x_scale * TRANSLATION_X_FACTOR
    y_translation = y_scale * TRANSLATION_Y_FACTOR
    print(f"transformation:[{x_scale},0,0,{x_translation},0,{y_scale},0,{y_translation},0,0,0.5,0,0,0,0,1]")

def main():
    if (len(sys.argv) != 3):
        print("Usage: python3 sprite_calculations.py [width (x) in pixels] [height (y) in pixels]")
        sys.exit(1)

    width = float(sys.argv[1])
    height = float(sys.argv[2])

    print_transformation(width, height)

if __name__ == "__main__":
    main()
