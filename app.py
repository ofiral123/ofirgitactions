import rich


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def count_unique_words(text):
    return len(set(text.lower().split()))


def most_common_word(text):
    d={}
    max_common=0
    most_common=None
    text=text.lower()
    for word in text.split():
        d[word]=d.get(word,0)+1
        max_common =max(d[word], max_common)
    for k in d:
        if d[k]==max_common:
            return k

    return None

def main():
    text = input("Enter text: ")

    rich.print("[bold green]Words:[/bold green]", count_words(text))
    rich.print("[bold cyan]Characters:[/bold cyan]", count_characters(text))
    rich.print("[bold yellow]Unique words:[/bold yellow]", count_unique_words(text))
    rich.print("[bold magenta]Most common word:[/bold magenta]", most_common_word(text))

if __name__ == "__main__":
    main()