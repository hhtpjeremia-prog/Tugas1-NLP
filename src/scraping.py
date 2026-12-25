import csv
import time
from pathlib import Path

from google_play_scraper import Sort, reviews

COUNTRY_CODE = "id"
LANGUAGE_CODE = "id"
REVIEWS_PER_APP = 2500
REQUEST_DELAY_SECONDS = 2
MINIMUM_TEXT_LENGTH = 3

SCRIPT_DIRECTORY = Path(__file__).parent
OUTPUT_FILE = SCRIPT_DIRECTORY.parent / "refdata" / "dataset.csv"
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

POSITIVE_RATINGS = {4, 5}
NEUTRAL_RATINGS = {3}
NEGATIVE_RATINGS = {1, 2}

FINTECH_APPS = {
    "Dana": "id.dana",
    "GoPay": "com.gojek.gopay",
    "OVO": "ovo.id",
    "Jago": "com.jago.digitalBanking",
    "SeaBank": "id.co.bankbkemobile.digitalbank",
    "Neobank": "com.bnc.finance",
    "Allo Bank": "com.alloapp.yump",
    "Blu": "com.bcadigital.blu",
    "Kredivo": "com.finaccel.android",
    "BCA Mobile": "com.bca",
}


def map_rating_to_sentiment(star_rating: int) -> str:
    if star_rating in POSITIVE_RATINGS:
        return "positif"
    if star_rating in NEUTRAL_RATINGS:
        return "netral"
    return "negatif"


def fetch_app_reviews(
    app_name: str,
    package_id: str,
    target_count: int,
) -> list[dict]:
    collected_reviews = []
    pagination_token = None

    while len(collected_reviews) < target_count:
        remaining = target_count - len(collected_reviews)
        batch_size = min(remaining, 200)

        result, pagination_token = reviews(
            package_id,
            lang=LANGUAGE_CODE,
            country=COUNTRY_CODE,
            sort=Sort.NEWEST,
            count=batch_size,
            continuation_token=pagination_token,
        )

        if not result:
            break

        for single_review in result:
            review_text = single_review.get("content", "")
            star_rating = single_review.get("score", 0)

            if len(review_text.strip().split()) < MINIMUM_TEXT_LENGTH:
                continue

            collected_reviews.append({
                "app_name": app_name,
                "review_text": review_text.strip(),
                "star_rating": star_rating,
                "sentiment": map_rating_to_sentiment(star_rating),
            })

        time.sleep(REQUEST_DELAY_SECONDS)

        if pagination_token is None:
            break

    return collected_reviews


def save_reviews_to_csv(reviews_data: list[dict], output_path: Path) -> None:
    fieldnames = ["app_name", "review_text", "star_rating", "sentiment"]

    with open(output_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(reviews_data)


def print_dataset_summary(reviews_data: list[dict]) -> None:
    total = len(reviews_data)
    sentiment_counts = {}
    app_counts = {}

    for review in reviews_data:
        sentiment = review["sentiment"]
        app = review["app_name"]
        sentiment_counts[sentiment] = sentiment_counts.get(sentiment, 0) + 1
        app_counts[app] = app_counts.get(app, 0) + 1

    print(f"\nTotal sampel: {total}")
    print("\nDistribusi sentimen:")
    for sentiment, count in sorted(sentiment_counts.items()):
        percentage = (count / total) * 100
        print(f"  {sentiment}: {count} ({percentage:.1f}%)")

    print("\nDistribusi per aplikasi:")
    for app, count in sorted(app_counts.items()):
        percentage = (count / total) * 100
        print(f"  {app}: {count} ({percentage:.1f}%)")


if __name__ == "__main__":
    all_reviews = []

    for app_name, package_id in FINTECH_APPS.items():
        print(f"Scraping {app_name} ({package_id})...")
        try:
            app_reviews = fetch_app_reviews(
                app_name=app_name,
                package_id=package_id,
                target_count=REVIEWS_PER_APP,
            )
            all_reviews.extend(app_reviews)
            print(f"  -> {len(app_reviews)} ulasan terkumpul")
        except Exception as scraping_error:
            print(f"  -> Gagal: {scraping_error}")

    if all_reviews:
        save_reviews_to_csv(all_reviews, OUTPUT_FILE)
        print_dataset_summary(all_reviews)
        print(f"\nDataset disimpan ke {OUTPUT_FILE}")
    else:
        print("\nTidak ada data yang berhasil dikumpulkan.")
