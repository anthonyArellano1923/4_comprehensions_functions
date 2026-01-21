"""from pkg.modulo_1 import func_1, func_2
from pkg.modulo_2 import func_3, func_4"""

import pkg


def main():
    print(pkg.url)
    print(pkg.modulo_1.func_1())
    print(pkg.modulo_2.func_3())


if __name__ == "__main__":
    main()
