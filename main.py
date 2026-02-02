# Main function for Pyssword. 
# You won't find much useful code here if your looking for backend stuff. This file
# mainly just calls functions from files in the 'utils' directory. Look there if you
# want stuff on how Pyssword handles cryptography and databases.

import argparse
from utils.database import (
    createDatabase,
    addPassword,
    getPassword,
    updatePassword,
    deletePassword
)
from utils.cryptography import verifyMasterPassword


def interactiveMode():
    print("[*] Welcome.")
    option = input("[CMDS] add, retrieve, update, delete: ")

    if option == "add":
        addPassword(
            input("[+] Enter service name: "),
            input("[+] Enter username: "),
            input("[+] Enter password: ")
        )
        print("[*] Added.")

    elif option == "retrieve":
        pwd = getPassword(
            input("[?] Enter service name: "),
            input("[?] Enter username: ")
        )
        print(f"[*] Password: {pwd}" if pwd else "[!] Not found.")

    elif option == "update":
        updatePassword(
            input("[?] Enter service name: "),
            input("[?] Enter username: "),
            input("[+] Enter new password: ")
        )
        print("[*] Updated.")

    elif option == "delete":
        deletePassword(
            input("[?] Enter service name: "),
            input("[?] Enter username: ")
        )
        print("[*] Deleted.")


def main():
    verifyMasterPassword()
    createDatabase()

    parser = argparse.ArgumentParser(prog="pyssword")
    sub = parser.add_subparsers(dest="cmd")

    for name in ("add", "update"):
        p = sub.add_parser(name)
        p.add_argument("-s", "--service", required=True)
        p.add_argument("-u", "--username", required=True)
        p.add_argument("-p", "--password", required=True)

    get = sub.add_parser("get")
    get.add_argument("-s", "--service", required=True)
    get.add_argument("-u", "--username", required=True)

    delete = sub.add_parser("delete")
    delete.add_argument("-s", "--service", required=True)
    delete.add_argument("-u", "--username", required=True)

    args = parser.parse_args()

    if not args.cmd:
        interactiveMode()
        return

    if args.cmd == "add":
        addPassword(args.service, args.username, args.password)
    elif args.cmd == "get":
        print(getPassword(args.service, args.username) or "[!] Not found.")
    elif args.cmd == "update":
        updatePassword(args.service, args.username, args.password)
    elif args.cmd == "delete":
        deletePassword(args.service, args.username)


if __name__ == "__main__":
    main()

