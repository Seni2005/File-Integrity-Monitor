Built a Python file integrity checker that uses SHA256 hashes to detect unauthorized modifications, additions, or deletions.

How to use it:

1. Create a baseline (initial snapshot), run:
   python integrity_checker.py init ./test_folder

--> Stores SHA256 of all files into hashes.json.

2. Modify / delete / add a file,

3. Verify the contents of the file, run:
   python integrity_checker.py verify ./test_folde

And you will see output like this:

[MODIFIED] test_folder/secret.txt
[DELETED] test_folder/old.txt
[NEW] test_folder/newfile.txt

Depending on what changes you have made.
