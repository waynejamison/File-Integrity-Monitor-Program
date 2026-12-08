File Integrity Monitoring (FIM)
Overview
This project is a Python-based File Integrity Monitoring tool designed to detect changes to files using cryptographic hashing. The program compares a file's current hash against its original hash to determine whether its contents have been modified.

Project Objectives
Understand how file integrity monitoring works.
Use SHA-256 hashing to verify file integrity.
Detect potential file modifications.
Apply Python programming to real-world cybersecurity concepts.
Intended Features
Generate SHA-256 file hashes.
Establish a baseline hash.
Compare current hashes against the baseline.
Notify the user when file integrity has changed.
Technologies Used
Python
Hashlib
SHA-256
Git and GitHub
How It Works
The program reads a selected file.
A SHA-256 hash is generated as a baseline.
The file is checked again and a new hash is generated.
The two hashes are compared.
If the hashes do not match, a modification is detected.
Cybersecurity Applications
File integrity monitoring is used by security teams to detect unauthorized file modifications, identify potential security incidents, and monitor critical system files.

This project demonstrates a simplified version of the file integrity monitoring capabilities found in enterprise security tools.

Future Improvements
Monitor multiple files.
Monitor entire directories.
Store baseline hashes in a separate file.
Generate timestamped security alerts.
Automate periodic integrity checks.
Project Status
In Development

Author
Wayne Jamison Cybersecurity Student

Status: Ready for review

Demo: https://youtu.be/sEjBCY3Y3zQ

Walkthrough: https://www.youtube.com/watch?v=Tv5sWWUmJ9Y