import sentry_sdk

def init_sentry():
    sentry_sdk.init(
        dsn="https://e998d9de6479ed1bd2990846c3bc9503@o4511336233697280.ingest.de.sentry.io/4511336247984208",
        send_default_pii=True,
    )

def main():
    text = input("Введіть дані: ")

    if text.strip() == "":
        raise ValueError("Помилка, рядок порожній")
    else:
        print("Помилок не знайдено")

if __name__ == "__main__":
    init_sentry()
    main()