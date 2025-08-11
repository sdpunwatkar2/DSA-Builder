#!/usr/bin/env python3
"""
DSA Code Generator - generator.py
Interactive CLI to generate code files from templates.
"""
import argparse, os, sys, textwrap

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")

def list_algorithms():
    algos = []
    if not os.path.exists(TEMPLATES_DIR):
        return algos
    for name in sorted(os.listdir(TEMPLATES_DIR)):
        path = os.path.join(TEMPLATES_DIR, name)
        if os.path.isdir(path):
            algos.append(name)
    return algos

def list_languages(algo):
    langs = []
    path = os.path.join(TEMPLATES_DIR, algo)
    if not os.path.exists(path):
        return langs
    for fname in os.listdir(path):
        if fname.endswith(".txt"):
            langs.append(fname[:-4])
    return langs

def load_template(algo, lang):
    path = os.path.join(TEMPLATES_DIR, algo, lang + ".txt")
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def render(template, context):
    # Simple placeholder replacement: {{KEY}} -> context['KEY']
    out = template
    for k, v in context.items():
        out = out.replace("{{"+k+"}}", v)
    return out

def interactive():
    print("DSA Code Generator - Interactive mode")
    algos = list_algorithms()
    print("Available algorithms:", ", ".join(algos))
    algo = input("Enter algorithm name (e.g., binary_search): ").strip()
    if algo not in algos:
        print("Unknown algorithm.")
        return
    langs = list_languages(algo)
    print("Available languages for", algo, ":", ", ".join(langs))
    lang = input("Enter language (python/cpp/java): ").strip().lower()
    if lang not in langs:
        print("Language template not found.")
        return
    filename = input("Output filename (leave empty for default): ").strip()
    template = load_template(algo, lang)
    name = algo.replace("_", " ").title()
    code = render(template, {"NAME": name})
    if not filename:
        ext = {"python": ".py", "cpp": ".cpp", "java": ".java"}.get(lang, ".txt")
        filename = algo + ext
    with open(filename, "w", encoding="utf-8") as f:
        f.write(code)
    print("Wrote", filename)

def cli(args):
    if args.list:
        algos = list_algorithms()
        print("Algorithms:", ", ".join(algos))
        return
    if args.algo:
        algo = args.algo
        lang = args.lang or "python"
        try:
            template = load_template(algo, lang)
        except FileNotFoundError:
            print("Template not found for", algo, lang)
            return
        code = render(template, {"NAME": algo.replace("_", " ").title()})
        out = args.out or (algo + (".py" if lang=="python" else ".cpp" if lang=="cpp" else ".java"))
        with open(out, "w", encoding="utf-8") as f:
            f.write(code)
        print("Generated", out)
    else:
        interactive()

def main():
    p = argparse.ArgumentParser(description="Generate DSA code templates")
    p.add_argument("--list", action="store_true", help="List available algorithms")
    p.add_argument("--algo", help="Algorithm name (folder in templates)")
    p.add_argument("--lang", help="Language (python/cpp/java)")
    p.add_argument("--out", help="Output filename")
    args = p.parse_args()
    cli(args)

if __name__ == "__main__":
    main()
