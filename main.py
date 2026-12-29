from __future__ import print_function
import argparse
import os


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the research prototype on one image file.")
    parser.add_argument("image", metavar="chest_xray_image")
    args = parser.parse_args(argv)

    if not os.path.isfile(args.image):
        parser.error("input image must be an existing regular file")

    # Defer optional ML dependencies until input arguments have been validated.
    import numpy as np
    from Models.Model import GenerateModel
    from Utils.utilities import get_data, print_result

    np.set_printoptions(suppress=True, formatter={'float_kind': '{:f}'.format})
    img = get_data(args.image)
    model = GenerateModel().prelim_model()
    prediction = model.predict(img)
    print_result(prediction)


if __name__ == '__main__':
    main()
