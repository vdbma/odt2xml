import argparse
from pathlib import Path
import sys

from .convert import odt2xml,xml2odt


def parse_args(sys_args):
    parser = argparse.ArgumentParser(
        prog="odt2xml",
        description="Extract and compress odt files to and from xml"
        )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "-x",
        action="store_true",
        default=False,
        help="Extract mode"
    )
    group.add_argument(
        "-z",
        action="store_true",
        default=False,
        help="Compress mode"
    )
    parser.add_argument(
            "-v",
        action="store_true",
        default=False,
        help="Verbose mode"
        )
    

    parser.add_argument(
        "-f",
        metavar="ODT_FILE",
        type=Path,
        help="Path of odt archive to extract or create",
        required=True
    )

    parser.add_argument(
        "DIRECTORY",
        type=Path,
        default=Path("./"),
        nargs="?",
        help='Location to extract / where to find files to compress. Default is "./" ',
    )

    return parser.parse_args(sys_args)





def main(argv: list[str] | None = None):
    if argv is None:
        argv = sys.argv[1:]
    args = parse_args(argv)

    if args.x:
        odt2xml(args.f,args.DIRECTORY,verbose=args.v)
    elif args.z:
            xml2odt(args.DIRECTORY,args.f,verbose=args.v)
