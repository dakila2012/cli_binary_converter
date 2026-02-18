import argparse
import sys

def main():
    parser = argparse.ArgumentParser(
        description="CLI Binary Converter",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s bin2dec 101010
  %(prog)s dec2bin 42
  %(prog)s bin2text 0100100001100101011011000110110001101111
  %(prog)s text2bin "Hello"
        """
    )
    subparsers = parser.add_subparsers(dest="command", help="Conversion type", required=True)

    # bin2dec
    bin2dec_parser = subparsers.add_parser("bin2dec", help="Convert binary string to decimal")
    bin2dec_parser.add_argument("binary", help="Binary string (spaces ignored)")

    # dec2bin
    dec2bin_parser = subparsers.add_parser("dec2bin", help="Convert decimal to binary string")
    dec2bin_parser.add_argument("decimal", type=int, help="Decimal number")

    # bin2text
    bin2text_parser = subparsers.add_parser("bin2text", help="Convert binary string to text (8-bit ASCII)")
    bin2text_parser.add_argument("binary", help="Binary string (spaces ignored, must be multiple of 8 bits)")

    # text2bin
    text2bin_parser = subparsers.add_parser("text2bin", help="Convert text to binary string (8-bit ASCII)")
    text2bin_parser.add_argument("text", help="Text string")

    args = parser.parse_args()

    if args.command == "bin2dec":
        binary_clean = args.binary.replace(" ", "")
        if not binary_clean or not all(c in "01" for c in binary_clean):
            print("Error: Invalid binary string", file=sys.stderr)
            sys.exit(1)
        result = int(binary_clean, 2)
        print(result)

    elif args.command == "dec2bin":
        binary = bin(args.decimal)[2:]
        print(binary)

    elif args.command == "bin2text":
        binary_clean = args.binary.replace(" ", "")
        if len(binary_clean) % 8 != 0 or not all(c in "01" for c in binary_clean):
            print("Error: Invalid binary string (must be multiple of 8 bits, only 0s and 1s)", file=sys.stderr)
            sys.exit(1)
        text = ""
        for i in range(0, len(binary_clean), 8):
            byte = binary_clean[i : i + 8]
            try:
                char = chr(int(byte, 2))
                text += char
            except ValueError:
                print("Error: Invalid byte in binary string", file=sys.stderr)
                sys.exit(1)
        print(text)

    elif args.command == "text2bin":
        binary = "".join(bin(ord(c))[2:].zfill(8) for c in args.text)
        print(binary)

if __name__ == "__main__":
    main()
