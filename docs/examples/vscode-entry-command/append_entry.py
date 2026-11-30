import sys

from os import listdir
from datetime import datetime
from subprocess import run
from time import sleep

JOURNAL_DIRECTORY = "temp/journal/"
DELAY = 0.5 # Change based on whether the cursor moves to bottom when executing 'VSCode entry command' task

journal_contents = listdir(JOURNAL_DIRECTORY)

entry_name = datetime.today().strftime('%d-%m-%y.md')

print(entry_name)

if entry_name in journal_contents:
    print("TRUE")
    run(['code', '--reuse-window', f'{JOURNAL_DIRECTORY}{entry_name}'])
    sleep(DELAY) 
    sys.exit(0)
else:
    print("FALSE")
    file = open(f'{JOURNAL_DIRECTORY}{entry_name}', 'x')
    run(['code', '--reuse-window', f'{JOURNAL_DIRECTORY}{entry_name}'])
    sleep(DELAY) # Change based on whether the cursor moves to bottom when executing 'VSCode entry command' task
    sys.exit(0)

sys.exit("aa! errors")