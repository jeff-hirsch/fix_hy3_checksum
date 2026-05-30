# Fix the checksum for Hytek .hy3 files

Replaces the checksum in the hy3 format file. Use if you need to hand-edit a Hytek hy3 file prior to importing into a different software tool.

## Usage

python fix_hy3_checksum <filename>
Note: does not currently support spaces in file names

## References

- SDIF File format
  - Not exactly the same as hy3 file, but pretty close. Does not include the checksum algorithm, but describes most of the other field names

- Source of HY3 checksum description
  - https://groups.google.com/g/sdif-forum/c/60WpYBNa8FE?pli=1
