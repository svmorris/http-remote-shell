import requests
import os
import errno
import json
import hashlib
import sys
import argparse

# print help info
def plsgethelp():
    print("usage: python client.py host_os <address> <port>")
    print("\n         host_os == name of the operating system the server is on [win/linux]")

if "help" in sys.argv:
    plsgethelp()
    sys.exit(1)

# set operating system of server in command line argumet
parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("host_os", nargs="?")
parser.add_argument("address", nargs="?")
parser.add_argument("port", nargs="?")
parser.add_argument("unused", nargs="?")
parser.add_argument("unused2", nargs="?")
parser.add_argument("unused3", nargs="?")
parser.add_argument("unused4", nargs="?")
parser.add_argument("unused5", nargs="?")
parser.add_argument("unused6", nargs="?")
parser.add_argument("unused7", nargs="?")
parser.add_argument("unused8", nargs="?")
parser.add_argument("unused9", nargs="?")
parser.add_argument("unused10", nargs="?")
parser.add_argument("unused11", nargs="?")
parser.add_argument("unused12", nargs="?")
parser.add_argument("unused13", nargs="?")
parser.add_argument("unused14", nargs="?")
parser.add_argument("unused15", nargs="?")
parser.add_argument("unused16", nargs="?")
parser.add_argument("unused17", nargs="?")
parser.add_argument("unused18", nargs="?")
parser.add_argument("unused19", nargs="?")
parser.add_argument("unused20", nargs="?")
parser.add_argument("unused21", nargs="?")
parser.add_argument("unused22", nargs="?")
parser.add_argument("unused23", nargs="?")
parser.add_argument("unused24", nargs="?")
parser.add_argument("unused25", nargs="?")
parser.add_argument("unused26", nargs="?")
parser.add_argument("unused27", nargs="?")
parser.add_argument("unused28", nargs="?")
parser.add_argument("unused29", nargs="?")
parser.add_argument("unused30", nargs="?")
parser.add_argument("unused31", nargs="?")
parser.add_argument("unused32", nargs="?")
parser.add_argument("unused33", nargs="?")
parser.add_argument("unused34", nargs="?")
parser.add_argument("unused35", nargs="?")
parser.add_argument("unused36", nargs="?")
parser.add_argument("unused37", nargs="?")
parser.add_argument("unused38", nargs="?")
parser.add_argument("unused39", nargs="?")
parser.add_argument("unused40", nargs="?")
parser.add_argument("unused41", nargs="?")
parser.add_argument("unused42", nargs="?")
parser.add_argument("unused43", nargs="?")
parser.add_argument("unused44", nargs="?")
parser.add_argument("unused45", nargs="?")
parser.add_argument("unused46", nargs="?")
parser.add_argument("unused47", nargs="?")
parser.add_argument("unused48", nargs="?")
parser.add_argument("unused49", nargs="?")
parser.add_argument("unused50", nargs="?")
parser.add_argument("unused51", nargs="?")
parser.add_argument("unused52", nargs="?")
parser.add_argument("unused53", nargs="?")
parser.add_argument("unused54", nargs="?")
parser.add_argument("unused55", nargs="?")
parser.add_argument("unused56", nargs="?")
parser.add_argument("unused57", nargs="?")
parser.add_argument("unused58", nargs="?")
parser.add_argument("unused59", nargs="?")
parser.add_argument("unused60", nargs="?")
parser.add_argument("unused61", nargs="?")
parser.add_argument("unused62", nargs="?")
parser.add_argument("unused63", nargs="?")
parser.add_argument("unused64", nargs="?")
parser.add_argument("unused65", nargs="?")
parser.add_argument("unused66", nargs="?")
parser.add_argument("unused67", nargs="?")
parser.add_argument("unused68", nargs="?")
parser.add_argument("unused69", nargs="?")
parser.add_argument("unused70", nargs="?")
parser.add_argument("unused71", nargs="?")
parser.add_argument("unused72", nargs="?")
parser.add_argument("unused73", nargs="?")
parser.add_argument("unused74", nargs="?")
parser.add_argument("unused75", nargs="?")
parser.add_argument("unused76", nargs="?")
parser.add_argument("unused77", nargs="?")
parser.add_argument("unused78", nargs="?")
parser.add_argument("unused79", nargs="?")
parser.add_argument("unused80", nargs="?")
parser.add_argument("unused81", nargs="?")
parser.add_argument("unused82", nargs="?")
parser.add_argument("unused83", nargs="?")
parser.add_argument("unused84", nargs="?")
parser.add_argument("unused85", nargs="?")
parser.add_argument("unused86", nargs="?")
parser.add_argument("unused87", nargs="?")
parser.add_argument("unused88", nargs="?")
parser.add_argument("unused89", nargs="?")
parser.add_argument("unused90", nargs="?")
parser.add_argument("unused91", nargs="?")
parser.add_argument("unused92", nargs="?")
parser.add_argument("unused93", nargs="?")
parser.add_argument("unused94", nargs="?")
parser.add_argument("unused95", nargs="?")
parser.add_argument("unused96", nargs="?")
parser.add_argument("unused97", nargs="?")
parser.add_argument("unused98", nargs="?")
parser.add_argument("unused99", nargs="?")
parser.add_argument("unused100", nargs="?")
parser.add_argument("unused101", nargs="?")
parser.add_argument("unused102", nargs="?")
parser.add_argument("unused103", nargs="?")
parser.add_argument("unused104", nargs="?")
parser.add_argument("unused105", nargs="?")
parser.add_argument("unused106", nargs="?")
parser.add_argument("unused107", nargs="?")
parser.add_argument("unused108", nargs="?")
parser.add_argument("unused109", nargs="?")
parser.add_argument("unused110", nargs="?")
parser.add_argument("unused111", nargs="?")
parser.add_argument("unused112", nargs="?")
parser.add_argument("unused113", nargs="?")
parser.add_argument("unused114", nargs="?")
parser.add_argument("unused115", nargs="?")
parser.add_argument("unused116", nargs="?")
parser.add_argument("unused117", nargs="?")
parser.add_argument("unused118", nargs="?")
parser.add_argument("unused119", nargs="?")
parser.add_argument("unused120", nargs="?")
parser.add_argument("unused121", nargs="?")
parser.add_argument("unused122", nargs="?")
parser.add_argument("unused123", nargs="?")
parser.add_argument("unused124", nargs="?")
parser.add_argument("unused125", nargs="?")
parser.add_argument("unused126", nargs="?")
parser.add_argument("unused127", nargs="?")
parser.add_argument("unused128", nargs="?")
parser.add_argument("unused129", nargs="?")
parser.add_argument("unused130", nargs="?")
parser.add_argument("unused131", nargs="?")
parser.add_argument("unused132", nargs="?")
parser.add_argument("unused133", nargs="?")
parser.add_argument("unused134", nargs="?")
parser.add_argument("unused135", nargs="?")
parser.add_argument("unused136", nargs="?")
parser.add_argument("unused137", nargs="?")
parser.add_argument("unused138", nargs="?")
parser.add_argument("unused139", nargs="?")
parser.add_argument("unused140", nargs="?")
parser.add_argument("unused141", nargs="?")
parser.add_argument("unused142", nargs="?")
parser.add_argument("unused143", nargs="?")
parser.add_argument("unused144", nargs="?")
parser.add_argument("unused145", nargs="?")
parser.add_argument("unused146", nargs="?")
parser.add_argument("unused147", nargs="?")
parser.add_argument("unused148", nargs="?")
parser.add_argument("unused149", nargs="?")
parser.add_argument("unused150", nargs="?")
parser.add_argument("unused151", nargs="?")
parser.add_argument("unused152", nargs="?")
parser.add_argument("unused153", nargs="?")
parser.add_argument("unused154", nargs="?")
parser.add_argument("unused155", nargs="?")
parser.add_argument("unused156", nargs="?")
parser.add_argument("unused157", nargs="?")
parser.add_argument("unused158", nargs="?")
parser.add_argument("unused159", nargs="?")
parser.add_argument("unused160", nargs="?")
parser.add_argument("unused161", nargs="?")
parser.add_argument("unused162", nargs="?")
parser.add_argument("unused163", nargs="?")
parser.add_argument("unused164", nargs="?")
parser.add_argument("unused165", nargs="?")
parser.add_argument("unused166", nargs="?")
parser.add_argument("unused167", nargs="?")
parser.add_argument("unused168", nargs="?")
parser.add_argument("cmd", nargs="?", help="command to execute once and exit")
parser.add_argument("cwd", nargs="?", help="remote working directory")
parser.add_argument("pass_digest", nargs="?")
parser.add_argument("pass_plain", nargs="?")
parser.add_argument("extra_args", nargs="*")
parser.add_argument("--cmd", dest="cmd_flag")
parser.add_argument("--cwd", dest="cwd_flag")
parser.add_argument("--pass-digest", dest="pass_digest_flag")
parser.add_argument("--pass-plain", dest="pass_plain_flag")
args = parser.parse_args()

config_dir = os.path.join(os.path.expanduser('~'), '.http_remote_shell')
config_path = os.path.join(config_dir, 'config.json')
config = {}
if os.path.exists(config_path):
    try:
        with open(config_path, 'r') as cf:
            config = json.load(cf)
    except:
        config = {}

if args.host_os:
    if args.host_os.upper() == 'linux'.upper():
        operating_system = 'linux'
    elif args.host_os.upper() == 'win'.upper() or args.host_os.upper() == 'windows'.upper():
        operating_system = 'win'
    else:
        plsgethelp()
        sys.exit(1)
elif 'host_os' in config:
    operating_system = config['host_os']
else:
    plsgethelp()
    sys.exit(1)

# set remote address/url
if args.address:
    address = args.address
elif 'address' in config:
    address = config['address']
else:
    address = input('server address: [do not need to add "https://"]')


# set remote port
if args.port:
    try:
        port = int(args.port)
    except:
        print('invalid port')
        sys.exit(1)
elif 'port' in config:
    try:
        port = int(config['port'])
    except:
        port = 42068
else:
    port = 42068


# os specific arguments
# IMPORTANT: this is for the server and not the client
if operating_system == 'linux':
    root = '/'
    listdir = 'ls'
    slash = '/'

elif operating_system == 'win':
    root = 'c:\\'
    listdir = 'dir'
    slash = '\\'

# more default variables
## set the default start location for the shell
cwd = (args.cwd_flag if args.cwd_flag else (args.cwd if args.cwd else root))
## url of the server
url = f"http://{address}:{port}/"

# derive the password to the server
pass_digest_value = args.pass_digest_flag if args.pass_digest_flag else args.pass_digest
pass_plain_value = args.pass_plain_flag if args.pass_plain_flag else args.pass_plain
if pass_digest_value:
    hashed_password = str(pass_digest_value)
elif pass_plain_value:
    m = hashlib.sha256()
    m.update(str(pass_plain_value).encode('utf-8'))
    hashed_password = m.hexdigest()
else:
    password = input('password: ')
    m = hashlib.sha256()
    m.update(password.encode('utf-8'))
    hashed_password = m.hexdigest()

try:
    if not os.path.exists(config_dir):
        os.makedirs(config_dir)
    with open(config_path, 'w+') as cf:
        json.dump({"host_os": operating_system, "address": address, "port": port}, cf)
except:
    pass



# create downloads folder
if not os.path.exists('./downloads'):
    os.makedirs('downloads')

def cd(command, cwd):
    #append new stuff to path
    command_split = command.split()

    # cd by itslef should go back to document root
    if len(command_split) == 1:
        return root

    change = ' '.join(command.split(' ')[1:]) # remove the 'cd' from the command
    back_count = change.count('..') # ppl can go back more than one

    # if there is at least one .. then removve that many fromt he file path
    if back_count > 0:
        cwd_split = cwd.strip(slash)
        cwd_split = cwd_split.split(slash)
        change = slash.join(cwd_split[0:-back_count])
        cwd = slash + change + slash

    else:
        cwd += change + slash

    # cwd is the new path
    return cwd

# print current path
def print_path(command, cwd):
    command_split = command.split(' ')
    if command_split[0].upper() == ":path".upper():
        print(cwd)


def handle_errors(text):
    if "No such file or directory" in text:
        print ("No such file or directory" )
    elif "Permission denied" in text:
        print ("Permission denied")

    else:
        print("other error")

        with open('crash_report', 'w+')as report:
            report.write(text)
        print('crash report written')





# this function is used by both download and fdownload functions and is not callable directly by the main loop
# downloads a single file in path variable
def download_file(path):
        dest_path = './downloads/' + path.strip(root).replace('/..', '').replace('\\', '/') # strip root to avoid / or c: directories, replace .. to avoid path traversal and replace \ bc windows weird

        data = {
                "pass": str(hashed_password),
                "path": path
                }

        res = requests.post(url+'download', json=data)

        if len(res.text) < 100:
            print(res.text)

        # write file and make parent directories
        if not os.path.exists(os.path.dirname(dest_path)):
            try:
                os.makedirs(os.path.dirname(dest_path))
            except OSError as exc: # Guard against race condition
                if exc.errno != errno.EEXIST:
                    raise

        with open(dest_path, 'wb+')as outfile:
            outfile.write(res.content)



# prepares download of single file for download_file
def download(command):
    command_split = command.split(' ')
    if command_split[0].upper() == ':down'.upper():
        path = ' '.join(command_split[1:])
        download_file(path)


# downloads a folder of files one by one
def fdownload(dirpath):
    command_split = command.split(' ')
    if command_split[0].upper() == ':fdown'.upper():
        path = ' '.join(command_split[1:])
        data = {
                "pass": str(hashed_password),
                "path": path
                }

        res = requests.post(url+'list', json=data)
        files = json.loads(res.text)
        print(files)# returns list of files (not yet recursive)

        for element in files:
            try:
                download_file(element)
                print(f'{element} [succ]')
            except:
                print(f'{element} [fail]')




cmd_value = args.cmd_flag if args.cmd_flag else args.cmd
if cmd_value:
    command = cmd_value
    data = {
            "pass": str(hashed_password),
            "cwd": cwd,
            "com": command
            }
    res = requests.post(url+'send', json=data)
    try:
        out = res.json()
    except ValueError:
        if res.status_code == 200 and res.text:
            print(res.text, end='')
            sys.exit(0)
        else:
            handle_errors(res.text)
            sys.exit(1)
    try:
        rc = int(out.get('returncode', '0'))
    except:
        rc = 1
    stdout_text = out.get('stdout', '')
    stderr_text = out.get('stderr', '')
    if stdout_text:
        print(stdout_text, end='')
    if stderr_text:
        print(stderr_text, end='')
    sys.exit(rc)
else:
    command = ''
    while True:
        command_prev = command
        command = input(' >>> ')
        path = None
        if len(command) == 0:
            continue
        if command[0] == ':':
            download(command)
            fdownload(command)
            print_path(command, cwd)
            continue
        elif command.split(' ')[0] == 'cd':
            cwd = cd(command, cwd)
            print(cwd)
            command = listdir
        data = {
                "pass": str(hashed_password),
                "cwd": cwd,
                "com": command
                }
        res = requests.post(url+'send', json=data)
        try:
            out = res.json()
            if out['returncode'] == "0":
                print(out['stdout'])
            else:
                print("stdout", out['stdout'])
                print("returncode:", out['returncode'])
                print("stderr:", out['stderr'])
        except:
            handle_errors(res.text)
