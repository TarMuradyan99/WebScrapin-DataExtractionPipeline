import logging
from pathlib import Path

from data.cleaner import clean_records
from data.transformer import to_dataframe
from exporters.csv_exporter import export_csv
from exporters.excel_exporter import export_excel
from scraper.base_scraper import BaseScraper
from scraper.pagination import iter_pages
from scraper.product_parser import parse_products


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    scraper = BaseScraper()
    all_records = []

    for url in iter_pages(scraper.base_url, scraper.max_pages):
        html = scraper.fetch(url)
        records = parse_products(html, url)
        all_records.extend(records)

    cleaned = clean_records(all_records)
    df = to_dataframe(cleaned)

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    export_csv(df, output_dir / "products.csv")
    export_excel(df, output_dir / "products.xlsx")

    logging.info("Saved %s records", len(df))


if __name__ == "__main__":
    main()
