# odt2xml

This package converts odt file to human readable xml files and vice versa.


## Installation
With pip
```
pip install odt2xml
```

or with uv (recommended)

```
uv tool install odt2xml
```

## Usage

```
$ uvx odt2xml -h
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

## Pre-commit hook

**CAUTION: This likely does not respect pre-commit's philosophy of not modifying the current commit.**

Add to your `.pre-commit-config.yaml`

```yaml
  - repo: https://github.com/vdbma/odt2xml
    rev: v1.1.0
    hooks:
      - id: odt2xml
        verbose: true
        python: python3.15
```

When running, it will extract all odt files in the repo and add the extracted comment to the git tree. Files found in `Pictures/` directories AND exceeding 100 KB will be tracked with git lfs.

I strongly recommend using `verbose: true` to see what is happening.

See an example at (https://github.com/vdbma/test_libreoffice2git).

After pulling you can recompress all documents with:
```
$ odt2xml-recompress-all
```
or with uv

```
$ uvx --from odt2xml odt2xml-recompress-all
```



## Based on
This is loosely based on https://github.com/timwiel/libreoffice2git
