import shlex

from filesystem.explorer import FileSystem


def print_help():
    print(
        """
=== VIRTUAL FILE EXPLORER ===

Perintah yang tersedia:
  mkdir <nama>             Membuat folder
  touch <nama> [ukuran]    Membuat file
  cd <path>                Berpindah folder
  ls                       Menampilkan isi folder
  pwd                      Menampilkan lokasi saat ini
  ln <target> <nama_link>  Membuat symbolic link
  rm <path>                Menghapus file/folder
  tree                     Menampilkan struktur folder
  tree --follow-links      Menampilkan struktur termasuk symbolic link
  help                     Menampilkan bantuan
  exit                     Keluar dari program
"""
    )


def main():
    fs = FileSystem()

    print("Virtual File Explorer")
    print("Ketik 'help' untuk melihat daftar perintah.")

    while True:
        try:
            command_input = input(f"{fs.current_path} $ ").strip()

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
                if len(args) not in (1, 2):
                    print("Penggunaan: touch <nama> [ukuran]")
                    continue

                size = int(args[1]) if len(args) == 2 else 0
                fs.touch(args[0], size)
                print(f"File '{args[0]}' berhasil dibuat.")
            elif command == "cd":
                if len(args) != 1:
                    print("Penggunaan: cd <path>")
                    continue

                fs.cd(args[0])
            elif command == "ls":
                if args:
                    print("Penggunaan: ls")
                    continue

                entries = fs.ls()

                if not entries:
                    print("(folder kosong)")
                else:
                    for entry in entries:
                        print(entry)
            elif command == "ln":
                if len(args) != 2:
                    print("Penggunaan: ln <target> <nama_link>")
                    continue

                fs.ln(args[0], args[1])
                print(
                    f"Symbolic link '{args[1]}' berhasil dibuat."
                )
            elif command == "rm":
                if len(args) != 1:
                    print("Penggunaan: rm <path>")
                    continue

                fs.rm(args[0])
                print(f"'{args[0]}' berhasil dihapus.")
            elif command == "tree":
                if len(args) == 0:
                    print(fs.tree())
                elif args == ["--follow-links"]:
                    print(fs.tree(follow_links=True))
                else:
                    print("Penggunaan: tree [--follow-links]")
            else:
                print(f"Perintah tidak dikenal: {command}")
                print("Ketik 'help' untuk melihat daftar perintah.")
        except (ValueError, FileNotFoundError, NotADirectoryError,
                IsADirectoryError) as error:
            print(f"Error: {error}")
        except Exception as error:
            print(f"Terjadi kesalahan: {error}")


if __name__ == "__main__":
    main()
    