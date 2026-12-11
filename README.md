# Secure File Shredder

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-CLI-lightgrey)

Overwrites a file with random data for several passes, then deletes it so it cannot be recovered.

## Features

- Overwrites files with random data for multiple passes, then zeroes them
- Deletes the file so normal recovery tools cannot restore it
- Confirmation prompt unless `--yes` is passed
- Reports bytes shredded and passes used

## How to Run

```bash
python3 secure_file_shredder.py --help
```

```bash
python3 secure_file_shredder.py secret.txt --passes 3 --yes
```

## Example Output

```
Shredded secret.txt (128 bytes, 3 passes) - file deleted.
```

## Author

**Shabd Vyas** — Junior AI Engineer
