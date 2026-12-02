# odt2xml

This package converts odt file to human readable xml files and vice versa.

## Usage
```
$ uv run odt2xml -h
usage: odt2xml [-h] (-x | -z) [-v] -f ODT_FILE [DIRECTORY]

Extract and compress odt files to and from xml

positional arguments:
  DIRECTORY    Location to extract / where to find files to compress. Default is "./"

options:
  -h, --help   show this help message and exit
  -x           Extract mode
  -z           Compress mode
  -v           Verbose mode
  -f ODT_FILE  Path of odt archive to extract or create
```

## Examples

To extract `file.odt` into `file.odt.extracted/`
```
$ odt2xml -xf file.odt
```

To extract `file.odt` into `dir/file.odt.extracted/`
```
$ odt2xml -xf file.odt dir
```

To compress files in `dir/` into `new.odt`
```
$ odt2xml -zf new.odt dir
```

## Based on
This is loosely based on https://github.com/timwiel/libreoffice2git
