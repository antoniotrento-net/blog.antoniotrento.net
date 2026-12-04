from pathlib import Path
import argparse
import json


def main():
    directory = Path(__file__).parent
    queue = json.loads((directory / "coda-casi-reali.json").read_text(encoding="utf-8"))
    ready = {item["id"]: item for item in queue if item["status"] == "queued"}
    parser = argparse.ArgumentParser(description="Stampa un brief editoriale dalle fonti in coda.")
    parser.add_argument("id", nargs="?", choices=list(ready), help="Caso da preparare. Default: primo in coda.")
    args = parser.parse_args()
    if not ready:
        parser.exit(message="Nessun caso da preparare.\n")
    item = ready[args.id] if args.id else next(iter(ready.values()))
    repo = directory.parent
    plan = json.loads((repo / "_data" / "editorial_plan.yml").read_text(encoding="utf-8"))
    entry = next((entry for entry in plan if entry["slug"] == item["slug"]), None)
    if entry is None:
        parser.error(f"Slug assente dal piano editoriale: {item['slug']}")
    target = repo / "_posts" / f"{entry['date_file']}-{entry['slug']}.md"
    if not target.is_file():
        parser.error(f"Articolo da riscrivere assente: {target.relative_to(repo)}")

    print(f"# Brief per {entry['id']} – {entry['slug']}")
    print(f"\nArticolo italiano: {target.relative_to(repo).as_posix()}")
    print("Corrispondente inglese: verificarlo a partire da alt_url nel front matter.")
    print("\n## Fonti da consultare prima della bozza\n")
    for url in item["sources"]:
        print(f"- {url}")
    print(f"\n## Taglio\n\n{item['focus']}")
    print("\n## Controlli prima della pubblicazione\n")
    print("- Usare esempi, dati e limiti verificabili nelle fonti. Escludere materiale riservato.")
    print("- Mantenere permalink e date di uscita esistenti. Impostare last_modified_at alla revisione sostanziale.")
    print("- Conservare le coppie IT/EN esistenti. Pianificare esplicitamente le eventuali nuove traduzioni.")
    print("- Controllare i link, la build Jekyll e l'output della sitemap.")
    print("- Preparare al massimo una coppia a settimana. Registrare la pubblicazione nella coda solo dopo il push.")


if __name__ == "__main__":
    main()
