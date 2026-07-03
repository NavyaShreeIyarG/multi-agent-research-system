from pathlib import Path
from datetime import datetime

from rich.console import Console
from rich.panel import Panel

from agents import (
    summary_chain,
    writer_chain,
    critic_chain
)

from tools import web_search

from utils import (
    extract_urls,
    scrape_multiple_urls,
    combine_documents,
    clean_text
)

from pdf_generator import generate_pdf
console = Console()

REPORT_FOLDER = Path("reports")
REPORT_FOLDER.mkdir(exist_ok=True)


def save_report(report):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    md_path = REPORT_FOLDER / f"report_{timestamp}.md"

    pdf_path = REPORT_FOLDER / f"report_{timestamp}.pdf"

    with open(md_path, "w", encoding="utf8") as f:

        f.write(report)

    generate_pdf(report, str(pdf_path))

    return md_path, pdf_path


def run_pipeline(topic):

    console.rule("[bold blue]Multi-Agent Research Pipeline")

    # --------------------------------------------------
    # STEP 1
    # --------------------------------------------------

    console.print("\n[cyan]Step 1 : Searching Web...[/cyan]")

    search_results = web_search.invoke(topic)

    console.print(f"Found {len(search_results)} search results.")

    # --------------------------------------------------
    # STEP 2
    # --------------------------------------------------

    console.print("\n[cyan]Step 2 : Extracting URLs...[/cyan]")

    urls = extract_urls(search_results)

    for u in urls:
        console.print(u)

    # --------------------------------------------------
    # STEP 3
    # --------------------------------------------------

    console.print("\n[cyan]Step 3 : Scraping Websites...[/cyan]")

    articles = scrape_multiple_urls(urls)

    console.print(f"Scraped {len(articles)} articles.")

    # --------------------------------------------------
    # STEP 4
    # --------------------------------------------------

    console.print("\n[cyan]Step 4 : Combining Articles...[/cyan]")

    combined = combine_documents(articles)

    combined = clean_text(combined)

    # --------------------------------------------------
    # STEP 5
    # --------------------------------------------------

    console.print("\n[cyan]Step 5 : Summarizing Research...[/cyan]")

    summary = summary_chain.invoke(
        {
            "research": combined
        }
    )

    # --------------------------------------------------
    # STEP 6
    # --------------------------------------------------

    console.print("\n[cyan]Step 6 : Writing Report...[/cyan]")

    report = writer_chain.invoke(
        {
            "topic": topic,
            "research": summary
        }
    )

    # --------------------------------------------------
    # STEP 7
    # --------------------------------------------------

    console.print("\n[cyan]Step 7 : Reviewing Report...[/cyan]")

    review = critic_chain.invoke(
        {
            "report": report
        }
    )

    # --------------------------------------------------
    # SAVE
    # --------------------------------------------------

    md_path, pdf_path = save_report(report)

    console.print()

    console.print(
        Panel.fit(
            report,
            title="Final Report",
            border_style="green"
        )
    )

    console.print()

    console.print(
        Panel.fit(
            review,
            title="Critic Review",
            border_style="yellow"
        )
    )

    console.print()

    console.print(f"[green]Markdown:[/green] {md_path}")
    console.print(f"[green]PDF:[/green] {pdf_path}")

    return report, review

if __name__ == "__main__":

    topic = input("Enter Research Topic : ")

    run_pipeline(topic)