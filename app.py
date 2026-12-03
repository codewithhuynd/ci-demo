import sys

from score import is_valid_score


def main(argv):
    if len(argv) != 2:
        print("Cach dung: python app.py <diem>")
        return 2
    try:
        value = float(argv[1])
    except ValueError:
        print("Loi: diem phai la so")
        return 2
    if is_valid_score(value):
        print("Hop le")
        return 0
    print("Khong hop le")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
