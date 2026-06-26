#!/usr/bin/env python3
import os
import argparse

def should_exclude(path_parts, exclude_name):
    return exclude_name in path_parts

def main():
    parser = argparse.ArgumentParser(description="Dump project files content into a single file.")
    parser.add_argument('--input', required=True, help='Ruta del proyecto')
    parser.add_argument('--exclude', required=False, help='Nombre del directorio a excluir')
    args = parser.parse_args()

    input_path = os.path.abspath(args.input)
    exclude_name = args.exclude

    output_file = os.path.join(os.getcwd(), "output_content.txt")

    with open(output_file, 'w', encoding='utf-8', errors='ignore') as out:
        for root, dirs, files in os.walk(input_path):
            # Filtrar directorios excluidos
            if exclude_name:
                dirs[:] = [d for d in dirs if d != exclude_name]

            for file in files:
                file_path = os.path.join(root, file)

                # Ruta relativa desde el proyecto
                rel_path = os.path.relpath(file_path, input_path)

                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()

                    out.write(f"[{rel_path}]:\n")
                    out.write(content)
                    out.write("\n---\n")

                except Exception as e:
                    # Ignorar archivos que no se puedan leer
                    continue

    print(f"Contenido exportado a {output_file}")

if __name__ == "__main__":
    main()
