import shlex
import sys

from filesystem.explorer import FileSystem


def print_help():
    print(
        """
=== VIRTUAL FILE EXPLORER ===

Perintah yang tersedia:
  mkdir <nama>                 Membuat folder
  touch <nama> --size <n>      Membuat file berukuran n
  cd <path>                    Berpindah folder
  ls [path]                    Menampilkan isi folder (urut nama)
  pwd                          Menampilkan lokasi saat ini
  stat <path>                  Info node (lookup hash table)
  ln <target> <nama_link>      Membuat symbolic link
  rm <path>                    Menghapus file/link/folder kosong
  tree [--follow-links]        Menampilkan struktur folder
  find --size <min>..<max>     Mencari file berdasarkan ukuran (inklusif)
  check                        Memeriksa konsistensi semua index
  help                         Menampilkan bantuan
  exit                         Keluar dari program
"""
    )


def parse_int(text, label):
    try:
        return int(text)
    except ValueError:
        raise ValueError("%s harus bilangan bulat: '%s'" % (label, text))


def parse_touch_args(args):
    usage = "touch <nama> --size <n>"
    name = None
    size = 0
    i = 0
    while i < len(args):
        token = args[i]
        if token == "--size":
            if i + 1 >= len(args):
                raise ValueError("Penggunaan: " + usage)
            size = parse_int(args[i + 1], "Ukuran")
            i += 2
        elif token.startswith("--size="):
            size = parse_int(token[len("--size="):], "Ukuran")
            i += 1
        elif name is None:
            name = token
            i += 1
        else:
            size = parse_int(token, "Ukuran")
            i += 1
    if name is None:
        raise ValueError("Penggunaan: " + usage)
    return name, size


def parse_size_range(args):
    usage = "find --size <min>..<max>"
    if len(args) == 2 and args[0] == "--size":
        text = args[1]
    elif len(args) == 1 and args[0].startswith("--size="):
        text = args[0][len("--size="):]
    else:
        raise ValueError("Penggunaan: " + usage)

    parts = text.split("..")
    if len(parts) != 2:
        raise ValueError("Penggunaan: " + usage)
    return parse_int(parts[0], "Min"), parse_int(parts[1], "Max")


def get_btree_order(argv):
    if "--order" in argv:
        i = argv.index("--order")
        try:
            return int(argv[i + 1])
        except (IndexError, ValueError):
            print("Penggunaan: python main.py [--order N]")
            sys.exit(2)
    return 16


def main():
    try:
        fs = FileSystem(btree_order=get_btree_order(sys.argv[1:]))
    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(2)

    print("Virtual File Explorer")
    print("Ketik 'help' untuk melihat daftar perintah.")

    while True:
        try:
            command_input = input(f"{fs.current_path} $ ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        try:
            if not command_input:
                continue

            parts = shlex.split(command_input)
            command = parts[0].lower()
            args = parts[1:]

            if command in ("exit", "quit"):
                print("Keluar dari Virtual File Explorer.")
                break
            elif command == "help":
                print_help()
            elif command == "pwd":
                print(fs.current_path)
            elif command == "mkdir":
                if len(args) != 1:
                    print("Penggunaan: mkdir <nama>")
                    continue
                fs.mkdir(args[0])
                print(f"Folder '{args[0]}' berhasil dibuat.")
            elif command == "touch":
                name, size = parse_touch_args(args)
                fs.touch(name, size)
                print(f"File '{name}' berhasil dibuat (ukuran {size}).")
            elif command == "cd":
                if len(args) != 1:
                    print("Penggunaan: cd <path>")
                    continue
                fs.cd(args[0])
            elif command == "ls":
                if len(args) > 1:
                    print("Penggunaan: ls [path]")
                    continue
                entries = fs.ls(args[0] if args else None)
                if not entries:
                    print("(folder kosong)")
                else:
                    for entry in entries:
                        print(entry)
            elif command == "stat":
                if len(args) != 1:
                    print("Penggunaan: stat <path>")
                    continue
                for line in fs.stat(args[0]):
                    print(line)
            elif command == "ln":
                if len(args) != 2:
                    print("Penggunaan: ln <target> <nama_link>")
                    continue
                fs.ln(args[0], args[1])
                print(f"Symbolic link '{args[1]}' berhasil dibuat.")
            elif command == "rm":
                if len(args) != 1:
                    print("Penggunaan: rm <path>")
                    continue
                fs.rm(args[0])
                print(f"'{args[0]}' berhasil dihapus.")
            elif command == "tree":
                follow = "--follow-links" in args
                rest = [a for a in args if a != "--follow-links"]
                if len(rest) > 1:
                    print("Penggunaan: tree [--follow-links] [path]")
                    continue
                print(fs.tree(rest[0] if rest else None, follow_links=follow))
            elif command == "find":
                low, high = parse_size_range(args)
                lines, visited = fs.find_by_size(low, high)
                for line in lines:
                    print(line)
                print(f"-- {len(lines)} hasil, {visited} node B-tree dikunjungi")
            elif command == "check":
                problems = fs.check_consistency()
                if problems:
                    for problem in problems:
                        print("Masalah:", problem)
                else:
                    print("Semua index konsisten.")
            else:
                print(f"Perintah tidak dikenal: {command}")
                print("Ketik 'help' untuk melihat daftar perintah.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")
        except Exception as error:
            print(f"Terjadi kesalahan: {error}")


if __name__ == "__main__":
    main()
