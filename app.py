import rich


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def count_unique_words(text):
    return len(set(text.lower().split()))


def main():
    text = input("Enter text: ")

    rich.print("[bold green]Words:[/bold green]", count_words(text))
    rich.print("[bold cyan]Characters:[/bold cyan]", count_characters(text))
    rich.print("[bold yellow]Unique words:[/bold yellow]", count_unique_words(text))


if __name__ == "__main__":
    main()